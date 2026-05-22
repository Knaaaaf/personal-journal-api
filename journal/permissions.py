from rest_framework import permissions


class EhDono(permissions.BasePermission):
    
    message = 'Você não tem permissão para acessar esta entrada.'

    def has_object_permission(self, request, view, obj):
        return obj.autor == request.user


class EhEditorOuDono(permissions.BasePermission):

    message = 'Acesso negado.'

    def has_object_permission(self, request, view, obj):
        # Editores têm leitura livre
        if request.method in permissions.SAFE_METHODS:
            eh_editor = request.user.groups.filter(name='Editor').exists()
            if eh_editor:
                return True
        # Para qualquer outra ação, deve ser o dono
        return obj.autor == request.user
