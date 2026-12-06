from rest_framework import serializers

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


class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = [
            'id',
            'nome_pac',
            'datanasc',
            'numtelefone',
            'email',
        ]


class EspecialidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Especialidade
        fields = '__all__'


class ProfissionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfissionalSaude
        fields = '__all__'


class UnidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnidadeSaude
        fields = '__all__'


class ConsultaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consulta
        fields = '__all__'


class MedicamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicamento
        fields = '__all__'


class SolicitacaoMedicamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SolicitacaoMedicamento
        fields = '__all__'


class ItemSolicitacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemSolicitacao
        fields = '__all__'


class ContatoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contato
        fields = '__all__'
