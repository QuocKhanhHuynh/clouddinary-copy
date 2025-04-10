import graphene
from graphene import Mutation, String
from ..core.types import AccountError, Upload
import cloudinary
import cloudinary.uploader
from graphql import GraphQLError
from saleor.file_upload.models import FileStorage
from .types import IMAGE_FORMAT, UploadFileResponse
from saleor.settings import LIMIT_FILE_SIZE

# Configure Cloudinary
cloudinary.config(
    cloud_name='dzzqvl1b2',
    api_key='368232921749236',
    api_secret='qIdsk3-C7it_V0Zzvt3YlANie-I'
)

class UploadFile(Mutation):
    class Arguments:
        file = Upload(required=True)

    res = graphene.Field(UploadFileResponse)

    def mutate(self, info, file):
        try:
            print("type(file):", type(file))
            result = cloudinary.uploader.upload(info.context.FILES.get(file))
            print("result:", result)
            if result.get('format') not in IMAGE_FORMAT:
                raise GraphQLError("Unsupported file format.")
            if result.get('bytes') > LIMIT_FILE_SIZE:  # 5MB limit
                raise GraphQLError("File size exceeds the limit of 5MB.")
            FileStorage.objects.create(
                name=result.get('original_filename'),
                file_extension=result.get('format'),
                file_type=result.get('resource_type'),
                cloudinary_url=result.get('secure_url'),
                file_size=result.get('bytes'),
                metadata=result,
            )
            res = UploadFileResponse()
            res.cloudinary_url = result.get('secure_url')
            res.public_id = result.get('public_id')
            return UploadFile(res=res)
        except Exception as e:
            raise GraphQLError(f"Failed to upload file: {str(e)}")


class Mutation(graphene.ObjectType):
    upload_file = UploadFile.Field()

schema = graphene.Schema(mutation=Mutation) 