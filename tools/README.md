# 订阅发布

在 GitHub 仓库的 Settings → Secrets and variables → Actions 中设置仓库密钥 GITEE_TOKEN，使用有目标仓库写权限的专用凭据。签名私钥保留在发布者本地。

发布时更新 packages、README.md、index.json 和 index.json.sig，在仓库根目录运行以下命令（Python 3.9+ 和 cryptography）。

```sh
python3 tools/mirror.py --sign /path/to/local.key
git add packages README.md index.json index.json.sig .gitee
git commit -m "更新双源订阅"
git push origin main
```

main 有新提交时，Actions 会验证两个签名、版本和文件哈希，然后以一次提交更新 Gitee master，保留旧直链和其他未管理文件。签名不匹配、已发布文件内容变化或镜像时间较新时停止。修复权限或网络故障后，可手动运行 Publish Gitee mirror 重试。
