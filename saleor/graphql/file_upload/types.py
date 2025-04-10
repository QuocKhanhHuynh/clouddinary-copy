IMAGE_FORMAT = ["png", "jpg", "jpeg"]

import graphene
class UploadFileResponse(graphene.ObjectType):
    cloudinary_url = graphene.String()
    public_id = graphene.String()