$(function() {

	var thumnail = {

		ui : function(data) {

            // $.asyncLoadScript(restContextURL + 'res/libs/scidatasuite/datapp/datappSource.js');

			var selector = '#thumnail-images';

			var that = $('<div>').appendTo($(selector));

			if (data && data.length > 16)
				data = data.slice(0, 16);

			thumnail.listView = that
					.kendoListView({

						dataSource : data,

						template : kendo
								.template('<img imageName=${fileTitle} src="${URL}" />'),

						dataBound : function(e) {

							thumnail.length = e.sender.dataSource.view().length;
							thumnail.add = true;

							thumnail.controls(thumnail.length);

							thumnail.images = $(selector + " img");

							// 初始化显示图片名称
							$("#imageName").html(
									thumnail.images.eq(0).attr("imageName"));

							thumnail.autoplay();

							thumnail.zoom();
						}
					});
		},

		zoom : function() {

			$("#thumnail-images").on(
					"mouseover",
					function() {

						window.clearInterval(thumnail.interval);

						if (thumnail.currentControl) {

							var index = thumnail.currentControl.index();

							$("#zoom img").attr("src",
									thumnail.images.eq(index).attr("src"));

							$("#cursor").show();

							$("#zoom").show();
						}

					}).on("mouseout", function() {

				thumnail.autoplay();

				$("#cursor").hide();

				$("#zoom").hide();

			}).on(
					"mousemove",
					function(e) {

						var width = $(" #thumnail-images img").width();

						var height = $(" #thumnail-images img").height();

						var cursorWidth = $("#cursor").width();

						var cursorHeight = $("#cursor").height();

						var allowMaxLeft = width - cursorWidth;

						var allowMaxTop = height - cursorHeight;

						var left = e.pageX
								- $("#thumnail-images").offset().left
								- (cursorWidth / 2);
						var top = e.pageY - $("#thumnail-images").offset().top
								- (cursorHeight / 2);

						/* 判断获取的值是否能满足cursor DIV始终全部处于父容器中 */
						if (left < 0) {
							left = 0;
						} else if (left > allowMaxLeft) {
							left = allowMaxLeft;
						}
						if (top < 0) {
							top = 0;
						} else if (top > allowMaxTop) {
							top = allowMaxTop;
						}

						/* 实现cursor DIV随着鼠标移动的效果 */
						$("#cursor").css({
							"left" : left + "px",
							"top" : top + "px"
						});

						/* 实现放大效果 */
						var zoomImgWidth = $("#zoom img").width();
						var zoomImgHeigth = $("#zoom img").height();

						var zoomWidth = $("#zoom").width();
						var zoomHeigth = $("#zoom").height();

						var zoomImgLeft = -(left / allowMaxLeft)
								* (zoomImgWidth - zoomWidth);// 按比例调整图片的top和left
						var zoomImgTop = -(top / allowMaxTop)
								* (zoomImgHeigth - zoomHeigth);
						$("#zoom img").css({
							left : zoomImgLeft + "px",
							top : zoomImgTop + "px"
						});

					}).on("click", function() {

				var index = thumnail.currentControl.index();

				var url = thumnail.images.eq(index).attr("src");

				window.open(url, '_blank');
			});
		},

		switchs : function(current, hidden) {

			if (thumnail.currentControl
					&& thumnail.currentControl.removeClass('active'))
				;

			var that = thumnail.currentControl = current;

			that.addClass("active");

			var index = that.index();

			// 显示当前图片名称
			$("#imageName").html(thumnail.images.eq(index).attr("imageName"));

			var top = thumnail.images.eq(index).position().top;

			if (thumnail.listView) {

				var wrap = thumnail.listView;

				// 有多张图片时，上下移动效果
				if (wrap) {
					if (hidden) {
						wrap.css('top', -top);
					} else {
						wrap.animate({
							top : -top + "px"
						}, 200);
					}
				}
			}
		},

		autoplay : function() {

			if (thumnail.currentControl) {

				thumnail.interval = window.setInterval(function() {

					var index = (thumnail.currentControl.index() + 1)
							% thumnail.length;

					thumnail.switchs($("#thumnail-controls li").eq(index),
							!index);

				}, 3000);
			}
		},

		controls : function(length) {

			var ul = $('<ul>').appendTo($("#thumnail-controls"));;;

			if (length > 0) {

				thumnail.currentControl = $('<li>').addClass("active");

				ul.append(thumnail.currentControl);
			}

			for (var i = 1; i < length; i++) {
				ul.append("<li>");
			}

			$("#thumnail-controls li").on("mouseover", function() {

				thumnail.switchs($(this));

				window.clearInterval(thumnail.interval);

			}).on("mouseout", function() {

				thumnail.autoplay();
			});
		}
	};

	var modelKeywords;// 查询相关文献 参数

	var params = $.getRequestParam();

	var dataguid = params['dataguid'];

	var docId = params['docid'] ? params['docid'] : 0;

	/* 相关数据资源 */
	$("#relationData").kendoListView({

		dataSource : scidata.datasource.like({
			"docNum" : docId,
			"n" : 5
		}),

		template : kendo.template($("#relationDataTemp").html())

	});

	// 历史记录
	scidata.ui.dataStorage(undefined, undefined);

	scidata.ajax
			.dataentry(dataguid)
			.done(
					function(model) {
						if(model.opened) {

							// Project link (added on Sep 19,2017)
							if (model.projectGuid) {
								model.projectLink = contextURL + 'project/details.html?projectguid=' + model.projectGuid
								// if(model.programName == '973计划资源环境领域项目数据'){
								// 	model.projectLink = contextURL + 'project973/projectdetails.html?projectguid=' + model.projectGuid
								// }else if(model.programName == '国家重点研发计划专项'){
								// 	model.projectLink = contextURL + 'project/projectdetailsyf.html?projectguid=' + model.projectGuid
								// }else if(model.programName == '院战略性先导科技专项' || model.programName == '中国科学院战略性先导科技专项（B类）'){
								// 	model.projectLink = contextURL + 'project/projectdetailscas.html?projectguid=' + model.projectGuid
								// } else
								// 	model.projectLink = contextURL + 'project/projectdetails.html?projectguid=' + model.projectGuid
							} else {
								$(".project").hide();
							}// -- END -- Project link

							model.updatedTimeString = kendo.toString(new Date(
								model.updatedTime), "yyyy/MM/dd HH:mm");
							model.dataSize = $.fileSize(model.filesize);
							model.sendemail = (model.ownerEmail && model.ownerEmail != null)
								? ('mailto:' + model.ownerEmail)
								: undefined;
							model.modifyUrl = 'dataentry.html?edit=&dataguid='
								+ dataguid;
							model.OrderUrl = '/datapplication/OrderStepList.html?dataguid='
								+ dataguid;

							var rank = model.rank, imghtml = '';
							if (typeof rank !== 'number') {
								rank = 0;
							}
							var i = 1;
							;
							;
							for (; i <= rank; i++) {
								imghtml += "<img src='../res/images/activeRank.png' />";
							}
							for (; i <= 5; i++) {
								imghtml += "<img src='../res/images/noRank.png' />";
							}

							// 记录用户访问
							scidata.datacart.visitlogOp(dataguid, model.title, "科学数据");

							// 生成元数据链接二维码
							scidata.datacart.getQRcodeimg();

							model.rankHtml = imghtml;

							model.metahtml = "<h2>"+ model.title +"</h2>";

							model.metaUrl = "/data/datadetails.html?dataguid="+dataguid;

							var keywordsHtml = '';

							// modelKeywords:查询相关文献参数在此处赋值
							var keywords = modelKeywords = model.keywords;

							var arr = keywords.split(",");

							for (var i = 0; i < arr.length; i++) {

								var href = scidata.url.search("keyword") + arr[i];

								keywordsHtml += "<a href='" + href + "'>" + arr[i]
									+ "</a>&nbsp;&nbsp;&nbsp;";
							}
							model.keywordsHtml = keywordsHtml;

							if (model.disciplineCode
								&& model.disciplineCode != null
								&& model.disciplineCode != "null") {
								var disciplineCodeURL = scidata.url
										.search("disciplinecode")
									+ model.disciplineCode
									+ "&disciplinename="
									+ model.disciplineName;
								model.disciplineName = "<a href='"
									+ disciplineCodeURL + "'>"
									+ model.disciplineName + "</a>";
							} else {
								model.disciplineCode = "";
							}

							if (model.placeName && model.placeName != null
								&& model.placeName != "null") {
								var placeNameURL = scidata.url.search("placename")
									+ model.placeName;
								model.placeName = "<a href='" + placeNameURL + "'>"
									+ model.placeName + "</a>";
							} else {
								model.placeName = "";
							}

							if (model.ownerOrganization
								&& model.ownerOrganization != null
								&& model.ownerOrganization != "null") {
								var ownerOrganizationURL = scidata.url
										.search("ownerorganization")
									+ model.ownerOrganization;
								model.ownerOrganization = "<a href='/data/"
									+ ownerOrganizationURL + "'>"
									+ model.ownerOrganization + "</a>";
							} else {
								model.ownerOrganization = "";
							}

							if (model.ownerName && model.ownerName != null
								&& model.ownerName != "null") {
								var ownerNameURL = scidata.url.search("ownername")
									+ model.ownerName;
								model.ownerName = "<a href='/data/" + ownerNameURL
									+ "'>" + model.ownerName + "</a>";
							} else {
								model.ownerName = "";
							}

							if (!model.hits || model.hits == null
								|| model.hits == "null") {
								model.hits = "";
							}

							if (!model.doi || model.doi == null
								|| model.doi == "null") {
								model.doi = "";
								$("#doi").hide();
							}

							if (!model.cstr || model.cstr == null
								|| model.cstr == "null") {
								model.cstr = "";
								$("#cstr").hide();
							}

							if (typeof model.dataTimeDescription === 'string'
								&& $.trim(model.dataTimeDescription) != '') {
								model.datatime = model.dataTimeDescription;
							} else {
								model.datatime = $.stringfyDataTime(
									model.dataStartTime, model.dataEndTime,
									model.dataTimeScale);
							}

							if (!model.contactPerson || model.contactPerson == null
								|| model.contactPerson == "null") {
								model.contactPerson = "";
							}

							if (!model.contactEmail || model.contactEmail == null
								|| model.contactEmail == "null") {
								model.contactEmail = "";
							}

							if (!model.contactTel || model.contactTel == null
								|| model.contactTel == "null") {
								model.contactTel = "";
							}

							if (!model.organizationName
								|| model.organizationName == null
								|| model.organizationName == "null") {
								model.organizationName = "";
							}

							if (!model.organizationAddr
								|| model.organizationAddr == null
								|| model.organizationAddr == "null") {
								model.organizationAddr = "";
							}

							if (!model.organizationPostcode
								|| model.organizationPostcode == null
								|| model.organizationPostcode == "null") {
								model.organizationPostcode = "";
							} else {
								model.organizationPostcode = "（"
									+ model.organizationPostcode + "）";
							}

							model.organizationAddr = model.organizationAddr
								+ model.organizationPostcode;

//						$(".addToOrder").on("click", function() {
//
//							scidata.datacart.update(model);
//						});

							bbox = model.boundBox;

							// $.asyncLoadScript('/res/libs/ol/maps.js');

							// 数据详细描述
							if (!model.description || model.description == null
								|| model.description.length == 0) {
								model.description = "";
							} else {
								model.description = "<p>" + model.description
									+ "</p>";
							}

							if (!model.descDataSource
								|| model.descDataSource == null
								|| model.descDataSource.length == 0) {
								model.descDataSource = "";
							} else {
								model.descDataSource = "<b>数据来源</b><p>"
									+ model.descDataSource + "</p>";
							}

							if (!model.descMethod || model.descMethod == null
								|| model.descMethod.length == 0) {
								model.descMethod = "";
							} else {
								model.descMethod = "<b>数据产生或加工方法</b><p>"
									+ model.descMethod + "</p>";
							}

							if (!model.descProjection
								|| model.descProjection == null
								|| model.descProjection.length == 0) {
								model.descProjection = "";
							} else {
								model.descProjection = "<b>数据空间投影</b><p>"
									+ model.descProjection + "</p>";
							}

							if (!model.descQuality || model.descQuality == null
								|| model.descQuality.length == 0) {
								model.descQuality = "";
							} else {
								model.descQuality = "<b>数据质量说明</b><p>"
									+ model.descQuality + "</p>";
							}

							if (!model.descOthers || model.descOthers == null
								|| model.descOthers.length == 0) {
								model.descOthers = "";
							} else {
								model.descOthers = "<b>其他说明</b><p>"
									+ model.descOthers + "</p>";
							}

							model.desc = model.descDataSource + model.descMethod
								+ model.descProjection + model.descQuality
								+ model.descOthers; // model.description +

							if (model.online) {
								model.onlineText = '在线订单获取';
								model.onlineStep = '[1] 加入数据订单<br /> [2] 简单填写数据使用用途<br />[3] 在线下载数据';
								$(".download").hide();
							} else {
								model.onlineText = '订单审核后获取';
								model.onlineStep = '[1] 加入数据订单<br /> [2] 填写数据使用用途<br />[3] 等待人工审核<br />[4] 订单审核后下载获取';
							}

							model = kendo.observable(model);

							kendo.bind($('#content'), model);

							// 得到目前访问的数据，作为浏览记录
							var dataItem = window.dataItem = {
								title: model.title.replace(/,/g, ';'),
								href: '/data/datadetails.html?dataguid=' + dataguid
									+ "&docId=" + docId
							};

							scidata.ui.dataStorage(undefined, dataItem);

							// 加载地图控件
//						loadGoogleMap(bbox);
// 							loadTianDiMap(bbox);
						}else{
							window.location = contextURL+"dataError.html";
						}
					});

	scidata.ajax.datanav(dataguid).done(
			function(data) {

				var that = $('#theme-categories-title');

				function categories_html(index) {

					var html = '', categories = data[index].categories;

					for ( var i in categories) {

						html += "<a href='index.html?categoryId="
								+ categories[i].categoryId + "&publisherGuid="
								+ categories[i].publisherGuid + "'>"
								+ categories[i].categoryNamePath + "</a><br />"
					}

					return html;
				}

				if (data.length > 1) {

					that.html('');

					var content = $('#theme-categories');

					$('<input>').appendTo(that).kendoDropDownList({
						dataSource : data,
						dataTextField : "publisher",
						dataValueField : "index",
						dataBound : function(e) {

							content.html(categories_html(0));
						},
						change : function(e) {

							content.html(categories_html(e.sender.value()));
						}
					});

				} else if (data.length == 1) {

					that.html(categories_html(0));
				}
			});

	scidata.ajax.datacomponents(dataguid).done(
			function(data) {

				var TYPE = scidata.datacomponetType;

				// 下载数据样例 按钮 ,如果没有数据样例，隐藏该按钮，有多个取第一个
				var datasamples = data[TYPE.DAT_SAMPLE];
				if (datasamples && datasamples.length > 0) {
                    exname = datasamples[0].URL.replace(/^.*(\.[^\.\?]*)\??.*$/,'$1');

                    $(".download").attr({"href": datasamples[0].URL+"?filename=数据样例文件"+exname, "target": "_blank"});
				} else {
					$(".download").hide();
				}

				thumnail.ui(data[TYPE.THUMBNAIL]);

				$('<table>').appendTo($('#doc-content')).kendoListView({
					dataSource : data[TYPE.DOC],
					template : kendo.template($("#temp-files").html()),
					dataBound : function(res) {
						if (res.sender.dataSource._data.length == 0) {
							$("#docWrap").hide();
						}
					}
				});

				$('<table>').appendTo($('#datasamples')).kendoListView({
					dataSource : data[TYPE.DAT_SAMPLE],
					template : kendo.template($("#temp-files").html()),
					dataBound : function(res) {
						if (res.sender.dataSource._data.length == 0) {
							$("#samplesWrap").hide();
						}
					}
				});

				$('<table>').appendTo($('#datahttps')).kendoListView({
					dataSource : data[TYPE.DAT_HTTP],
					template : kendo.template($("#temp-links").html()),
					dataBound : function(res) {
						if (res.sender.dataSource._data.length == 0) {
							$("#httpsWrap").hide();
						}
					}
				});

				// if ($.browser.msie && $.browser.version == '7.0') {
				//
				// 	$("#content table").each(function(index, element) {
				// 		var html = $(element).html();
				// 		$(element).html("<tbody>" + html + "</tbody>");
				// 	});
				//
				// 	var dbs = $('<tbody>').appendTo(
				// 			$('<table>').addClass('k-widget k-listview')
				// 					.appendTo($('#datadbs')));
				//
				// 	dbs.kendoListView({
				// 		dataSource : data[TYPE.DAT_DB],
				// 		template : kendo.template($("#temp-dbs").html()),
				// 		dataBound : function(res) {
				// 			if (res.sender.dataSource._data.length == 0) {
				// 				$("#dbsWrap").hide();
				// 			}
				// 			$.supportFancybox();
				// 		}
				// 	});
				// } else {

					$('<table>').appendTo($('#datadbs')).kendoListView({
						dataSource : data[TYPE.DAT_DB],
						template : kendo.template($("#temp-dbs").html()),
						dataBound : function(res) {
							if (res.sender.dataSource._data.length == 0) {
								$("#dbsWrap").hide();
							}
							$.supportFancybox();
						}
					});
				// }
			});

	// 首次点击相关文献tab，加载列表
	$("#oneArt")
			.one(
					"click",
					function() {
					$(".about").show();
						// scidata.ajax
						// 		.relatedArticles(modelKeywords)
						kendo.extension.ajax({
						url: ESContextURL + "api/service/datappAdmin/cscd/getByExpr.json",
						data: {dataguid: dataguid, size: 10},
						type: "POST",
						dataType: "json"
							}).done(
										function(res) {

											var res = res.op_read, html = "";

											if (res.total > 0 ) {

												for ( var i in res.data) {
													var j = parseInt(i) + 1;

													// console.log('cscd', j)
													if (res.data[i].title != null
															&& res.data[i].title != "") {

														html += "<li class='floatWrap relatedTitle'><div class='float-left'>"
															+ "<img src='/res/images/cscd_logo.jpg' style='width: 40px;padding-right: 5px;' />"
																+ "<a target='_blank' href='"
																+ res.data[i].article_url
																+ "' title='" + res.data[i].title + res.data[i].citation + "'>" + j + "、"
																+ res.data[i].title
																+ "</a><span>"+ res.data[i].citation + "</span></div>";
														}
														html += "</li>";
													}
											}else {
												html += "<span style='color: red'>暂无相关文献</span>";
											}

											// 隐藏加载图片
											$("#loading1").hide();

											$("#relatedArticles").html(html);
										});
					});

	// 首次点击相关文献tab，加载列表
	$("#oneauthor")
		.one(
			"click",
			function() {
				$(".about").show();
				// scidata.ajax
				// 		.relatedArticles(modelKeywords)
				kendo.extension.ajax({
					url: ESContextURL + "api/service/datappAdmin/cscd/getByAuthor.json",
					data: {dataguid: dataguid, size: 10},
					type: "POST",
					dataType: "json"
				}).done(
					function(res) {

						var res = res.op_read, html = "";

						if (res.total > 0 ) {

							for ( var i in res.data) {
								var j = parseInt(i) + 1;

								// console.log('cscd', j)
								if (res.data[i].title != null
									&& res.data[i].title != "") {

									html += "<li class='floatWrap relatedTitle'><div class='float-left'>"
										+ "<img src='/res/images/cscd_logo.jpg' style='width: 40px;padding-right: 5px;' />"
										+ "<a target='_blank' href='"
										+ res.data[i].article_url
										+ "' title='" + res.data[i].title + res.data[i].citation + "'>" + j + "："
										+ res.data[i].title
										+ "</a><span>"+ res.data[i].citation + "</span></div>";
								}
								html += "</li>";
							}
						}else {
							html += "<span style='color: red'>暂无相关文献</span>";
						}

						// 隐藏加载图片
						$("#loading2").hide();

						$("#relatedAuthor").html(html);
					});
			});

	$(".tabs > ul li").on("click", function() {

		var className = 'active';

		var that = $(this);;;

		that.addClass(className);

		that.siblings().removeClass(className);

		var index = that.index();

		var pane = $(".tabs > div > div").eq(index);

		pane.addClass(className);

		pane.siblings().removeClass(className);

	});

	// 关注收藏数据
	$(".collection").on("click", function() {
		scidata.ajax.collection(dataguid);
	});

	// 使用本数据的用户
	$("#achievement").kendoPagableListView(
			{
				dataSource : scidata.datasource
						.datappAchievement(dataguid, 10/* pageSize */),
				template : kendo.template($('#temp-achievement').html())
			});


	// 将鼠标放到下载数据样例上
	$(".download").on("mouseover", function() {
		$("#suspend").show();
	}).on("mouseout", function() {
		$("#suspend").hide();
	});

//列出数据服务列表
    $(".addToOrder").on("click", function () {


        var d = loginURL
            + "?url="
            + window.location;

        var ltxt = "<div style='text-align: center'>登录后才能获取数据，是否登录或是注册账号？</div>";

        var isLogin = scidata.datappsource.isLogin;

        // console.log(username)

        if (username) {
            window.location = '/datapplication/OrderStepList.html?dataguid=' + dataguid;
        } else{
            new kendo.extension.MessageBox().confirm(ltxt, function () {

                window.location = '/datapplication/OrderStepList.html?dataguid=' + dataguid;

                return false;
            });
        }

    });
});



var bbox;
function loadGoogleMap(bbox) {

	$('#map').empty();

	var _view = new ol.View({
		projection : 'EPSG:4326',
		center : [105, 37],
		zoom : 2
	});

	var polygonFeature = null;


	var attribution = new ol.Attribution({
        html: 'Tiles &copy; <a href="http://services.arcgisonline.com/arcgis/rest/' +
            'services/Demographics/USA_Population_Density/MapServer/">ArcGIS</a>'
      });
    var projection = ol.proj.get('EPSG:4326');
    var projectionExtent = projection.getExtent();
    var size = ol.extent.getWidth(projectionExtent) / 256;
    var resolutions = new Array(14);
    var matrixIds = new Array(14);
    for (var z = 0; z < 14; ++z) {
      // generate resolutions and matrixIds arrays for this WMTS
      resolutions[z] = size / Math.pow(2, z);
      matrixIds[z] = z;
    }
	
	var OSM = new ol.layer.Tile({
//		opacity: 0.7,
//		source : new ol.source.OSM()
//		source : new ol.source.MapQuest({layer: 'sat'})
        source: new ol.source.WMTS({
          attributions: [attribution],
          url: 'http://t0.tianditu.com/vec_c/wmts',
          layer: 'vec',
          matrixSet: 'EPSG:4326',
          format: 'tiles',
          projection: projection,
          tileGrid: new ol.tilegrid.WMTS({
            origin: ol.extent.getTopLeft(projectionExtent),
            resolutions: resolutions,
            matrixIds: matrixIds
          }),
          style: 'default',
          wrapX: true
		})
//		source: new ol.source.TileWMS({
//            url: 'http://t0.tianditu.com/vec_c/wmts',
//            params: {'LAYERS': 'vec', 'TILED': true}
//          })
	});
	

	var map = new ol.Map({
		controls : ol.control.defaults().extend([new ol.control.FullScreen({
			source : 'map'
		})]),
		target : 'map',
		layers : [OSM],
		view : _view
	});

	if (bbox !== null) {

		var east = bbox.east, west = bbox.west, south = bbox.south, north = bbox.north;

		// console.log(east,west,south,north);

		polygonFeature = new ol.Feature(new ol.geom.Polygon([[[west, north],
				[west, south], [east, south], [east, north], [west, north]]]));

		var poly = polygonFeature.getGeometry();

		// console.log(poly);

		var zoom1 = poly.c[0] - 1;

		var lon = poly.getInteriorPoint().v[0];
		var lat = poly.getInteriorPoint().v[1];

		var polylayer = new ol.layer.Vector({
			source : new ol.source.Vector({
				features : [polygonFeature]
			}),
			style : new ol.style.Style({
				stroke : new ol.style.Stroke({
					width : 2,
					color : '#FF0000',
					opacity : 0.8
				}),
				fill : new ol.style.Fill({
					color : [0, 0, 255, 0.35]
				})
			})
		});

		map.setLayerGroup(new ol.layer.Group({
			layers : [OSM, polylayer]
		}));

		var size = /** @type {ol.Size} */
		(map.getSize());

		_view.setCenter([lon, lat]);

		_view.fit(poly, size, {
			padding : [50, 50, 50, 50],
			constrainResolution : false
		});

}
}
var map, rect, rectTool;
function loadTianDiMap(bbox) {

	map = new TMap("map");
	map.centerAndZoom(new TLngLat(105, 37), 2);
	map.enableHandleMouseScroll();

	var config = {
		projection : "EPSG:4326",
		type : "TMAP_NAVIGATION_CONTROL_LARGE", // 缩放平移的显示类型
		anchor : "TMAP_ANCHOR_TOP_LEFT", // 缩放平移控件显示的位置
		offset : [0, 0], // 缩放平移控件的偏移值
		showZoomInfo : true
	// 是否显示级别提示信息，true表示显示，false表示隐藏。
	};
	// 创建缩放平移控件对象
	control = new TNavigationControl(config);
	// 添加缩放平移控件
	// map.addControl(control);

	// alert(TProjection.getCode());

	// debugger;

//	console.log(bbox);

	if (bbox !== null) {

		var east = bbox.east, west = bbox.west, south = bbox.south, north = bbox.north;

		var config = {
			strokeColor : "#FF0000", // 折线颜色
			fillColor : "#FFFFFF", // 填充颜色。当参数为空时，折线覆盖物将没有填充效果
			strokeWeight : "2px", // 折线的宽度，以像素为单位
			opacity : 0.3, // 折线的透明度，取值范围0 - 1
			strokeStyle : "solid" // 折线的样式，solid或dashed
		};
		var bounds = new TBounds(west, south, east, north);
		var rect = new TRect(bounds, config);
		
		
		var leftbottom = bounds.getSouthWest();//new TLngLat(boundArr[0],boundArr[1]); 
		var righttop = bounds.getNorthEast();//new TLngLat(boundArr[2],boundArr[3]); 
		map.setViewport([leftbottom,righttop]); 
		// map.setBounds(bounds);

		map.addOverLay(rect);

	}
}
