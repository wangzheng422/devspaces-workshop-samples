const [owner,project]=(process.env.GITHUB_REPOSITORY||'wangzheng422/devspaces-workshop-samples').split('/');
const baseUrl=process.env.WORKSHOP_BASE_URL||'/'+project+'/';
module.exports={
  title:'OpenShift Dev Spaces Workshop',
  tagline:'From a Git link to a verified fix',
  url:'https://'+owner.toLowerCase()+'.github.io',baseUrl,
  trailingSlash:undefined,
  onBrokenLinks:'throw',
  markdown:{format:'md',hooks:{onBrokenMarkdownLinks:'throw'}},
  staticDirectories:['public'],
  scripts:[{src:baseUrl+'classroom/zoom.js',defer:true}],
  presets:[['classic',{docs:{path:'lessons',routeBasePath:'/',sidebarPath:'./sidebars.js',showLastUpdateTime:false},blog:false,theme:{customCss:'./theme.css'}}]],
  themeConfig:{
    navbar:{title:'Dev Spaces Workshop',items:[
      {to:'/',label:'English',position:'left'},
      {to:'/zh/',label:'中文',position:'left'},
      {href:'pathname:///classroom/index.html',label:'Search labs',position:'right',target:'_self'},
      {href:'pathname:///classroom/factory-en.html',label:'Factory URL',position:'right',target:'_self'},
      {href:'https://github.com/'+owner+'/'+project,label:'GitHub',position:'right'}]},
    docs:{sidebar:{autoCollapseCategories:true,hideable:true}},
    colorMode:{defaultMode:'light',respectPrefersColorScheme:true}
  }
};
