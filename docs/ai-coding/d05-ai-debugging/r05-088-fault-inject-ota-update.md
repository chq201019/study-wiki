---
title: "AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现"
description: "无线 OTA 升级、签名与回滚场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现

「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-088）。本页按故障注入与边界复现组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。」，核验日期 2026-12-16；算例口径种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078）。

## 事实速查与参数表：AI 辅助调试——无线 OTA 升级…（D05-new-088）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-new-088 |
| 主题焦点 | 无线 OTA 升级、签名与回滚场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-088 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-new-088 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-new-088 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-new-088 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-new-088 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-new-088 |

## 关键字段与命令速查表：AI 辅助调试——无线 OTA 升级…（D05-new-088）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-new-088） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-088 的版本、链接与复查周期 |

## 核验事实列表（D05-new-088）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-new-088）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-new-088）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-new-088）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-new-088）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-088）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-new-088）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-088）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-088）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-088）
- **事实 10：** 种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078）（D05-new-088）

## 场景说明与限制条件：AI 辅助调试——无线 OTA 升级…（D05-new-088）

对「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」而言（D05-new-088），最省时间的顺序是先核对 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按故障注入与边界复现执行并保留 `idf.py partition-table && idf.py partition-table-flash` 的原始输出。（记录 S3608-8235/1） 执行顺序采用单变量：先记录基线 `idf.py partition-table && idf.py partition-table-flash`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S3608-8235/2）

把以下内容写入 D05-new-088 的复现记录：定义注入矩阵：故障类型 × 强度 × 注入时刻（S3608-8235）。复核清单第 D05-new-088 项：定位失效阈值与错误处理路径，验证超时/重试/回滚（编号 S3608-8235）。现场记录要点：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。（D05-new-088）；填写时附上 D05-new-088 与编号 S3608-8235（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。

把上述事实落到无线 OTA 升级、签名与回滚场景：ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-new-088），最终以 `idf.py partition-table && idf.py partition-table-flash` 输出复核（D05-new-088 / S3608-8235）。把上述事实落到无线 OTA 升级、签名与回滚场景：esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-new-088），最终以 `idf.py partition-table && idf.py partition-table-flash` 输出复核（D05-new-088 / S3608-8235）。示例值核对行（D05-new-088 / S3608-8235）：16 B、CRC16=0x1698、-73 dBm、退避 8 s、token 1128/368、费用 USD 0.00078。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF OTA 升级文档的版本与访问日期（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。（记录 S3608-8235/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D05-new-088 记录不得只留结论。（记录 S3608-8235/4）

现场记录要点：故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。（D05-new-088）；填写时附上 D05-new-088 与编号 S3608-8235（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。执行故障注入与边界复现时注意：注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-088）；最终由 D05-new-088 的清单核验（S3608-8235）。对 D05-new-088 的验收而言，种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078）（D05-new-088）；核对通过后登记 S3608-8235。对 D05-new-088 的预算口径（S3608-8235）：输入 1128 token、输出 368 token、折算 USD 0.00078；伴随 0x1698/16 B/-73 dBm/8 s 的复算参数。

本页 D05-new-088 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕故障注入与边界复现收集可验证证据，种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078）。（记录 S3608-8235/5） 编号 S3608-8235（D05-new-088）的算例条件：CRC16=0x1698，帧长 16 B，信号 -73 dBm，重试退避 8 s，预算 1128+368 token（USD 0.00078）。验收以「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。（记录 S3608-8235/6）

现场记录要点：esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE；填写时附上 D05-new-088 与编号 S3608-8235。把上述事实落到无线 OTA 升级、签名与回滚场景：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查，最终以 `idf.py partition-table && idf.py partition-table-flash` 输出复核（D05-new-088 / S3608-8235）（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。工作底稿里应保留这一条：典型故障现象：写到 99% 重启后仍运行旧版本（D05-new-088 / S3608-8235）（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。

## 落地步骤要点（8 条）（D05-new-088）

1. **范围与完成定义。** 「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法故障注入与边界复现，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-088：对象无线 OTA 升级、签名与回滚，方法故障注入与边界复现，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fault-inject-ota-update，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-088：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-088：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-088）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：OTA 分区大小小于新镜像或分区表未更新；次级风险：HTTPS 服务器证书/时间校验失败。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-088）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078） 记录。边界记录（D05-new-088）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table && idf.py partition-table-flash` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-088）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-new-088）

以下命令按无线 OTA 升级、签名与回滚与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-088）（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078）
sha256sum evidence_D05-new-088.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-088）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 风险与证据矩阵（D05-new-088）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——无线 OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「AI 辅助调试——无线 OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「AI 辅助调试——无线 OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「AI 辅助调试——无线 OTA 升级…」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-088） |
| 检查维度 5 | 「AI 辅助调试——无线 OTA 升级…」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-088） |

## 预算、重试与时间口径（D05-new-088）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1128 token / 输出约 368 token | 按示例单价折算 USD 0.00078；种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -73 dBm，帧长 16 B，CRC16=0x1698 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-088 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-new-088）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-088）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-088）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-new-088）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-new-088）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-new-088）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-new-088）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3608 示例：帧长 16 B、CRC16=0x1698、RSSI -73 dBm、退避 8 s、输入约 1128 token/输出约 368 token（示例单价折算 USD 0.00078） 仅作口径说明，上板需仪器与环境记录（D05-new-088）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-new-088）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-088）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-088）。

## 放行检查（D05-new-088）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-new-088）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-new-088）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-new-088）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-new-088）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-new-088）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-new-088）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-088）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-new-088）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-088）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-088）

## 相关条目（D05-new-088）

- 配套深化页：[r05-deepen-088-fault-inject-ota-update-audit-license.md](r05-deepen-088-fault-inject-ota-update-audit-license.md)
- 同模块关联：[r05-006-context-pack-wifi-provision.md](r05-006-context-pack-wifi-provision.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-088）

以下来源用于「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界…」 口径核对（记录 D05-new-088），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-088）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-088）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-088）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-088）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-088）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-088）

---

**上一篇**：[抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收](./r05-087-instrument-capture-ota-update.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归](./r05-089-register-diff-ota-update.md)
