
function confirmarEliminacion(event, url) {
  event.preventDefault();
  if (confirm("¿Estás seguro de que deseas eliminar esta tarea?")) {
    window.location.href = url;
  }
}

function cambiarEstado(tareaId, nuevoEstado) {
  $.ajax({
    url: '/editar_estado/', // Ruta en Django que a definir
    type: 'POST',
    data: {
      'id': tareaId,
      'estado': nuevoEstado,
      'csrfmiddlewaretoken': $('input[name=csrfmiddlewaretoken]').val()
    },
    success: function (response) {
      alert("Estado actualizado correctamente");
      location.reload();
    },
    error: function (xhr, status, error) {
      alert("Error al actualizar el estado");
      console.error(error);
    }
  });
}


$(document).ready(function () {
  let hoy = new Date().toISOString().split('T')[0];
  $('input[type="date"]').attr('min', hoy);
});


$(document).ready(function () {
  $(".card, .table").hide().fadeIn(400);
});
