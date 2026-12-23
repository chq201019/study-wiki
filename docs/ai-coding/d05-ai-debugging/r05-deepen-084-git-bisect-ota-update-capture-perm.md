---
title: "深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「面向OTA 升级的Git Bisect 二分定位全流程」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-084-git-bisect-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱

「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-084）。本页按 Git Bisect 二分定位组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」）。」，核验日期 2026-12-16；算例口径种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794）。

## 事实与参数锚点：深化：面向OTA 升级的Git…（D05-deepen-084）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-084 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「面向OTA 升级的Git Bisect 二分定位全流程」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-084 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-084 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-084 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-084 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-deepen-084 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-084 |

## 协议字段与现象速查：深化：面向OTA 升级的Git Bisect…（D05-deepen-084）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-084） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-084 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-084）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-084）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-084）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-084）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-084）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-084）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-deepen-084）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-deepen-084）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-deepen-084）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-deepen-084）
- **事实 10：** 种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794）（D05-deepen-084）

## 对象拆解与边界：深化：面向OTA 升级的Git…（D05-deepen-084）

「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」（D05-deepen-084）不假设读者记住手册细节，先把无线 OTA 升级、签名与回滚的寄存器/协议字段与 Git Bisect 二分定位的观测点放到同一证据目录。（记录 S3233-3509/1） 如果 ESP-IDF OTA 升级文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3233-3509/2）

现场核对项（D05-deepen-084）：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查，同时保留 S3233-3509 的原始输出。对 D05-deepen-084 而言，典型故障现象：写到 99% 重启后仍运行旧版本，这是后续判定与回归的依据（S3233-3509）。对 D05-deepen-084 的验收而言，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；核对通过后登记 S3233-3509。

另一条可核验信息：日志样例：E (5100) esp_https_ota: Server certificate validation failed；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D05-deepen-084 / S3233-3509）。从风险控制角度，OTA 分区大小小于新镜像或分区表未更新；在 D05-deepen-084 中把它写成失败注入或回归用例（S3233-3509）。编号 S3233-3509（D05-deepen-084）的算例条件：CRC16=0xD451，帧长 121 B，信号 -83 dBm，重试退避 8 s，预算 753+473 token（USD 0.000794）。

若日志或抓包与预期不符，先复核 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D05-deepen-084）（补充：见「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」）。（记录 S3233-3509/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S3233-3509/4）

工作底稿里应保留这一条：写入后未调用 esp_ota_set_boot_partition 或未确认有效（D05-deepen-084 / S3233-3509）（补充：见「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」）。在无线 OTA 升级、签名与回滚任务里，找到最近可用的 good 标签/提交与当前 bad 提交，随后用 D05-deepen-084/S3233-3509 的记录对照预期。对 D05-deepen-084 而言，运行 git bisect run 自动定位首个坏提交，这是后续判定与回归的依据（S3233-3509）。本页 S3233-3509 复算样例：0xD451（CRC16）、121 B 载荷、-83 dBm、8 s、753/473 token、USD 0.000794，记录于 D05-deepen-084。

「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」是 D05-deepen-084 的核心记录：对象无线 OTA 升级、签名与回滚，方法 Git Bisect 二分定位，所有数值均标注来源/测试条件，种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794）。（记录 S3233-3509/5） 本页 D05-deepen-084 的种子算例（S3233-3509）：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（USD 0.000794）。本页 D05-deepen-084 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3233-3509/6）

具体到 D05-deepen-084：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-084）。在无线 OTA 升级、签名与回滚任务里，启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-084），随后用 D05-deepen-084/S3233-3509 的记录对照预期。本页证据要求写明：OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-084），并据此记录 S3233-3509。

## 落地步骤要点（8 条）（D05-deepen-084）

1. **范围与完成定义。** 「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法 Git Bisect 二分定位，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-084：对象无线 OTA 升级、签名与回滚，方法 Git Bisect 二分定位，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 git-bisect-ota-update-capture-perm，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-084：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-084：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖找到最近可用的 good 标签/提交与当前 bad 提交。与异常路径；保留 `idf.py partition-table && idf.py partition-table-flash` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-084）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-084）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794） 记录。边界记录（D05-deepen-084）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-084）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-deepen-084）

以下命令按无线 OTA 升级、签名与回滚与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-084）（补充：见「深化：面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794）
sha256sum evidence_D05-deepen-084.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-084）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 记录与判定表（D05-deepen-084）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向OTA 升级的Git Bisect…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：面向OTA 升级的Git Bisect…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：面向OTA 升级的Git Bisect…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：面向OTA 升级的Git Bisect…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-084） |
| 检查维度 5 | 「深化：面向OTA 升级的Git Bisect…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-084） |

## 资源与成本口径（D05-deepen-084）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 753 token / 输出约 473 token | 按示例单价折算 USD 0.000794；种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 121 B，CRC16=0xD451 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-084 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-084）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-084）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-084）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-084）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-084）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-084）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-deepen-084）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3233 示例：帧长 121 B、CRC16=0xD451、RSSI -83 dBm、退避 8 s、输入约 753 token/输出约 473 token（示例单价折算 USD 0.000794） 仅作口径说明，上板需仪器与环境记录（D05-deepen-084）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-084）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-084）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-084）。

## 验收核对表（D05-deepen-084）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-deepen-084）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-deepen-084）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-deepen-084）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-deepen-084）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-084）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-084）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-084）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-084）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-084）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-084）

## 相关条目（D05-deepen-084）

- 基础页：[r05-084-git-bisect-ota-update.md](r05-084-git-bisect-ota-update.md)
- 同模块关联：[r05-deepen-008-fault-inject-wifi-provision-weaknet-stress.md](r05-deepen-008-fault-inject-wifi-provision-weaknet-stress.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-084）

以下来源用于「深化：面向OTA 升级的Git Bisect…」 口径核对（记录 D05-deepen-084），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-084）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-084）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-084）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-084）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-084）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-084）

---

**上一篇**：[r05-deepen-083-core-dump-ota-update-egress-offli](./r05-deepen-083-core-dump-ota-update-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-085-hypothesis-loop-ota-update-mcp-pe](./r05-deepen-085-hypothesis-loop-ota-update-mcp-perm.md)
