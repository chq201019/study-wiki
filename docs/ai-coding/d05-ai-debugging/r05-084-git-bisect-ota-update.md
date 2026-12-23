---
title: "面向OTA 升级的Git Bisect 二分定位全流程"
description: "无线 OTA 升级、签名与回滚场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向OTA 升级的Git Bisect 二分定位全流程

「面向OTA 升级的Git Bisect 二分定位全流程」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-084）。本页按 Git Bisect 二分定位组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「面向OTA 升级的Git Bisect 二分定位全流程」）。」，核验日期 2026-12-16；算例口径种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774）。

## 场景锚点与输入事实：面向OTA 升级的Git Bisect…（D05-new-084）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-new-084 |
| 主题焦点 | 无线 OTA 升级、签名与回滚场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-084 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-new-084 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-new-084 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-new-084 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-new-084 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-new-084 |

## 故障现象与参数对照：面向OTA 升级的Git Bisect…（D05-new-084）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-new-084） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-084 的版本、链接与复查周期 |

## 本页事实清单（D05-new-084）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-new-084）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-new-084）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-new-084）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-new-084）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-084）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-084）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-084）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-084）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-084）
- **事实 10：** 种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774）（D05-new-084）

## 对象拆解与边界：面向OTA 升级的Git Bisect…（D05-new-084）

D05-new-084 记录的对象为无线 OTA 升级、签名与回滚，主验证命令 `idf.py partition-table && idf.py partition-table-flash`；本文用 Git Bisect 二分定位组织事实、操作与反例，种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774）。（记录 S3220-8883/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF OTA 升级文档的版本与访问日期。（记录 S3220-8883/2）

现场记录要点：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看（补充：见「面向OTA 升级的Git Bisect 二分定位全流程」）。（D05-new-084）；填写时附上 D05-new-084 与编号 S3220-8883。围绕 D05-new-084，启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-new-084）；该条对应记录编号 S3220-8883。检查 D05-new-084 时不要漏掉：OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-084）；把它对应到编号 S3220-8883 的命令输出。

另一条可核验信息：git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-084）；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D05-new-084 / S3220-8883）（补充：见「面向OTA 升级的Git Bisect 二分定位全流程」）。执行 Git Bisect 二分定位时注意：验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判（补充：见「面向OTA 升级的Git Bisect 二分定位全流程」）。（D05-new-084）；最终由 D05-new-084 的清单核验（S3220-8883）。本页 S3220-8883 复算样例：0xA654（CRC16）、108 B 载荷、-70 dBm、1 s、740/460 token、USD 0.000774，记录于 D05-new-084。

执行顺序采用单变量：先记录基线 `idf.py partition-table && idf.py partition-table-flash`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「面向OTA 升级的Git Bisect 二分定位全流程」）。（记录 S3220-8883/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类无线 OTA 升级、签名与回滚故障先读本页清单避免重复踩坑。（记录 S3220-8883/4）

在 D05-new-084 的证据表中补一行：种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774）（D05-new-084）（编号 S3220-8883）。在无线 OTA 升级、签名与回滚任务里，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE，随后用 D05-new-084/S3220-8883 的记录对照预期。把以下内容写入 D05-new-084 的复现记录：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查（S3220-8883）。示例值核对行（D05-new-084 / S3220-8883）：108 B、CRC16=0xA654、-70 dBm、退避 1 s、token 740/460、费用 USD 0.000774。

本页 D05-new-084 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕 Git Bisect 二分定位收集可验证证据，种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774）。（记录 S3220-8883/5） 编号 S3220-8883（D05-new-084）的算例条件：CRC16=0xA654，帧长 108 B，信号 -70 dBm，重试退避 1 s，预算 740+460 token（USD 0.000774）。最终交付包含：证据包、命令记录、种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774） 的预算说明、风险清单与验收签字。（记录 S3220-8883/6）

对 D05-new-084 而言，典型故障现象：写到 99% 重启后仍运行旧版本，这是后续判定与回归的依据（S3220-8883）。从无线 OTA 升级、签名与回滚的观测点出发，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；D05-new-084 的复跑结果记入 S3220-8883。复核 D05-new-084 时逐字确认：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB（S3220-8883）。

## 落地步骤要点（8 条）（D05-new-084）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py partition-table && idf.py partition-table-flash` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-084：对象无线 OTA 升级、签名与回滚，方法 Git Bisect 二分定位，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 把 ESP-IDF OTA 升级文档的适用版本、章节与本地 `idf.py partition-table && idf.py partition-table-flash` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 git-bisect-ota-update，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774） 仅用于说明计算口径。核验口径 D05-new-084：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-084：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖找到最近可用的 good 标签/提交与当前 bad 提交。与异常路径；保留 `idf.py partition-table && idf.py partition-table-flash` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-084）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-084）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774） 记录。边界记录（D05-new-084）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table && idf.py partition-table-flash` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-084）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-084）

以下命令按无线 OTA 升级、签名与回滚与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-084）（补充：见「面向OTA 升级的Git Bisect 二分定位全流程」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774）
sha256sum evidence_D05-new-084.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-084）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 核对、判定与证据矩阵（D05-new-084）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向OTA 升级的Git Bisect…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「面向OTA 升级的Git Bisect…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「面向OTA 升级的Git Bisect…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「面向OTA 升级的Git Bisect…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-084） |
| 检查维度 5 | 「面向OTA 升级的Git Bisect…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-084） |

## 时间窗口与预算（D05-new-084）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 740 token / 输出约 460 token | 按示例单价折算 USD 0.000774；种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 108 B，CRC16=0xA654 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-084 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-new-084）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-084）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-084）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-new-084）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-new-084）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-new-084）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-new-084）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3220 示例：帧长 108 B、CRC16=0xA654、RSSI -70 dBm、退避 1 s、输入约 740 token/输出约 460 token（示例单价折算 USD 0.000774） 仅作口径说明，上板需仪器与环境记录（D05-new-084）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-new-084）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-084）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-084）。

## 放行检查（D05-new-084）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-new-084）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-new-084）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-new-084）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-new-084）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-new-084）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-new-084）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-084）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-new-084）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-084）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-084）

## 相关页面（D05-new-084）

- 配套深化页：[r05-deepen-084-git-bisect-ota-update-capture-perm.md](r05-deepen-084-git-bisect-ota-update-capture-perm.md)
- 同模块关联：[r05-104-git-bisect-rtos-net-crash.md](r05-104-git-bisect-rtos-net-crash.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-084）

以下来源用于「面向OTA 升级的Git Bisect 二分定位全流程」 口径核对（记录 D05-new-084），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-084）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-084）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-084）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-084）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-084）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-084）

---

**上一篇**：[无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归](./r05-083-core-dump-ota-update.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战](./r05-085-hypothesis-loop-ota-update.md)
