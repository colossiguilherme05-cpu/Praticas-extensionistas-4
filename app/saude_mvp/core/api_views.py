from rest_framework import generics
from rest_framework.permissions import IsAdminUser

from .models import (
    Paciente,
    Especialidade,
    ProfissionalSaude,
    UnidadeSaude,
    Consulta,
    Medicamento,
    SolicitacaoMedicamento,
    ItemSolicitacao,
    Contato,
)

from .serializers import (
    PacienteSerializer,
    EspecialidadeSerializer,
    ProfissionalSerializer,
    UnidadeSerializer,
    ConsultaSerializer,
    MedicamentoSerializer,
    SolicitacaoMedicamentoSerializer,
    ItemSolicitacaoSerializer,
    ContatoSerializer,
)


class PacienteAPIView(generics.ListAPIView):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = [IsAdminUser]


class EspecialidadeAPIView(generics.ListAPIView):
    queryset = Especialidade.objects.all()
    serializer_class = EspecialidadeSerializer
    permission_classes = [IsAdminUser]


class ProfissionalAPIView(generics.ListAPIView):
    queryset = ProfissionalSaude.objects.all()
    serializer_class = ProfissionalSerializer
    permission_classes = [IsAdminUser]


class UnidadeAPIView(generics.ListAPIView):
    queryset = UnidadeSaude.objects.all()
    serializer_class = UnidadeSerializer
    permission_classes = [IsAdminUser]


class ConsultaAPIView(generics.ListAPIView):
    queryset = Consulta.objects.select_related(
        'id_pac', 'id_prof', 'id_uni'
    ).all()
    serializer_class = ConsultaSerializer
    permission_classes = [IsAdminUser]


class MedicamentoAPIView(generics.ListAPIView):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer
    permission_classes = [IsAdminUser]


class SolicitacaoMedicamentoAPIView(generics.ListAPIView):
    queryset = SolicitacaoMedicamento.objects.select_related(
        'id_pac'
    ).all()
    serializer_class = SolicitacaoMedicamentoSerializer
    permission_classes = [IsAdminUser]


class ItemSolicitacaoAPIView(generics.ListAPIView):
    queryset = ItemSolicitacao.objects.select_related(
        'id_solic', 'id_med'
    ).all()
    serializer_class = ItemSolicitacaoSerializer
    permission_classes = [IsAdminUser]


class ContatoAPIView(generics.ListAPIView):
    queryset = Contato.objects.all()
    serializer_class = ContatoSerializer
    permission_classes = [IsAdminUser]
