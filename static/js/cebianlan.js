$(document).ready(function() {
  $('#side-menu li:has(ul)').addClass('has-submenu').prepend('<span class="arrow"></span>');
  $('#side-menu .has-submenu > a').click(function(e) {
    e.preventDefault();
    var arrow = $(this).children('.arrow');
    arrow.toggleClass('down');
    $(this).siblings('ul').slideToggle();

    // 如果点击的是当前打开的菜单项，则不关闭其他菜单项
    if (!arrow.hasClass('down')) {
      $(this).parent().siblings('.has-submenu').removeClass('open').find('ul').slideUp();
    }
  });
});