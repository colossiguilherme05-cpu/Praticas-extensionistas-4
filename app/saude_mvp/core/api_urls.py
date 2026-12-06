from django.urls import path

from . import api_views

urlpatterns = [
    path('pacientes/', api_views.PacienteAPIView.as_view(), name='api_pacientes'),
    path('especialidades/', api_views.EspecialidadeAPIView.as_view(), name='api_especialidades'),
    path('profissionais/', api_views.ProfissionalAPIView.as_view(), name='api_profissionais'),
    path('unidades/', api_views.UnidadeAPIView.as_view(), name='api_unidades'),
    path('consultas/', api_views.ConsultaAPIView.as_view(), name='api_consultas'),
    path('medicamentos/', api_views.MedicamentoAPIView.as_view(), name='api_medicamentos'),
    path('solicitacoes/', api_views.SolicitacaoMedicamentoAPIView.as_view(), name='api_solicitacoes'),
    path('itens-solicitacao/', api_views.ItemSolicitacaoAPIView.as_view(), name='api_itens_solicitacao'),
    path('contatos/', api_views.ContatoAPIView.as_view(), name='api_contatos'),
]
