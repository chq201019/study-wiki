---
title: "来源可信度分级：OTA 升级 R05 实战"
description: "为网络协议/芯片事实制定来源分级与引用规范（官方/源码/实测/社区）；结合 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r05", "幻觉与事实核验", "新写", "ota-update", "topic/ota"]
category: AI 辅助开发
round: R05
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

# 来源可信度分级：OTA 升级 R05 实战

「来源可信度分级：OTA 升级 R05 实战」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-011）。 本页按 来源可信度分级 组织：验收命令为 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head`，通过标准为「每条关键事实有等级/链接」，核验日期 2026-12-16；算例口径 种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105）。

## 事实速查与参数表：来源可信度分级：OTA 升级 R05…（D14-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D14-new-011 |
| 主题焦点 | 为网络协议/芯片事实制定来源分级与引用规范（官方/源码/实测/社区）；结合 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义… · 记录 D14-new-011 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D14-new-011 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D14-new-011 |
| 主验证命令 | `grep -n 'RFC\\|docs.espressif\\|st.com' page.md \| head` · 记录 D14-new-011 |
| 验收指标 | 每条关键事实有等级/链接 · 记录 D14-new-011 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D14-new-011 |

## 硬件/网络参数速查：来源可信度分级：OTA 升级 R05 实战（D14-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D14-new-011） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-011 的版本、链接与复查周期 |

## 10 条具体事实（D14-new-011）

- **事实 1：** A 级：官方标准（RFC/OASIS/Bluetooth Core/IEEE）、原厂数据手册/参考手册/勘误。（D14-new-011）
- **事实 2：** B 级：官方 SDK 源码/头文件/应用笔记与官方论坛工程师回复。（D14-new-011）
- **事实 3：** C 级：可复现实测（抓包/台架）与可复现脚本；D 级：社区博客/模型输出仅作线索。（D14-new-011）
- **事实 4：** 引用标注等级、版本/日期与链接；D 级不得作为唯一依据。（D14-new-011）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D14-new-011）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-new-011）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D14-new-011）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-new-011）
- **事实 9：** 为网络协议/芯片事实制定来源分级与引用规范（官方/源码/实测/社区）：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D14-new-011）
- **事实 10：** 种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105）（D14-new-011）

## 工程场景与边界条件：来源可信度分级：OTA 升级 R05…（D14-new-011）

页面 D14-new-011 以 无线 OTA 升级、签名与回滚 为中心，不做范围外改动；主线 来源可信度分级，种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105）。（记录 S5220-7574/1） 若日志或抓包与预期不符，先复核 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D14-new-011）。（记录 S5220-7574/2）

记录 D14-new-011 的关键前提：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D14-new-011）；对应 S5220-7574 的证据文件。 对 D14-new-011 而言，为网络协议/芯片事实制定来源分级与引用规范（官方/源码/实测/社区）：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D14-new-011），这是后续判定与回归的依据（S5220-7574）。 复核清单第 D14-new-011 项：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间（编号 S5220-7574）。

在执行记录中补充：esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE，并由 D14-new-011 的验收清单核对（S5220-7574）。 面向 无线 OTA 升级、签名与回滚，HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；若偏差超阈值，按 D14-new-011 的步骤回退（S5220-7574）。 本页 S5220-7574 复算样例：0x5D24（CRC16）、68 B 载荷、-90 dBm、1 s、1340/540 token、USD 0.00105，记录于 D14-new-011。

风险前置检查：引用社区截图当规范；同时避免 无链接/无版本。两项都要写成失败注入或回归用例（补充：见「来源可信度分级：OTA 升级 R05 实战」）。（记录 S5220-7574/3） 本页算例/预算口径：种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5220-7574/4）

具体到 D14-new-011：典型故障现象：写到 99% 重启后仍运行旧版本。 把上述事实落到 无线 OTA 升级、签名与回滚 场景：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff，最终以 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 输出复核（D14-new-011 / S5220-7574）。 具体到 D14-new-011：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB。 编号 S5220-7574（D14-new-011）的算例条件：CRC16=0x5D24，帧长 68 B，信号 -90 dBm，重试退避 1 s，预算 1340+540 token（USD 0.00105）。

对「来源可信度分级：OTA 升级 R05 实战」而言（D14-new-011），最省时间的顺序是先核对 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按 来源可信度分级 执行并保留 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 的原始输出。（记录 S5220-7574/5） 本页 S5220-7574 复算样例：0x5D24（CRC16）、68 B 载荷、-90 dBm、1 s、1340/540 token、USD 0.00105，记录于 D14-new-011。 本页算例/预算口径：种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5220-7574/6）

具体到 D14-new-011：补充 A/B 级来源与实测证据。 执行 来源可信度分级 时注意：B 级：官方 SDK 源码/头文件/应用笔记与官方论坛工程师回复。（D14-new-011）；最终由 D14-new-011 的清单核验（S5220-7574）。 复核 D14-new-011 时逐字确认：引用标注等级、版本/日期与链接；D 级不得作为唯一依据。（D14-new-011）（S5220-7574）。

## 方法要点（8 条）（D14-new-011）

1. **范围与完成定义。** 「来源可信度分级：OTA 升级 R05 实战」的第一约束是边界：对象 无线 OTA 升级、签名与回滚，方法 来源可信度分级，禁止把示例值当实测，任何范围外优化另立任务。 记录 D14-new-011：对象 无线 OTA 升级、签名与回滚，方法 来源可信度分级，验收命令 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 source-grading，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D14-new-011：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D14-new-011：先执行 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D14-new-011）：每条关键事实有等级/链接；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D14-new-011）：引用社区截图当规范；次级风险 无链接/无版本。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D14-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D14-new-011）：下次重跑 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D14-new-011）

以下命令按 无线 OTA 升级、签名与回滚 与 来源可信度分级 的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-011）。

```bash
grep -n 'RFC\|docs.espressif\|st.com' page.md | head
python3 tools/source_audit.py docs/network/ --min-grade B
curl -sI https://www.rfc-editor.org/rfc/rfc7252.html | head -3
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105）
sha256sum evidence_D14-new-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-011）

```json
{
  "topic": "source-grading",
  "domain": "ota-update",
  "steps": [
    "制定来源分级与引用模板。",
    "对现有页面抽查来源等级。"
  ],
  "checks": [
    "每条关键事实有等级/链接",
    "A/B 级占比达标",
    "D 级仅作线索"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D14-new-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「来源可信度分级：OTA 升级 R05 实战」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「来源可信度分级：OTA 升级 R05 实战」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「来源可信度分级：OTA 升级 R05 实战」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「来源可信度分级：OTA 升级 R05 实战」核对：每条关键事实有等级/链接 | 是否满足「每条关键事实有等级/链接」 | 命令 `grep -n 'RFC\\|docs.espressif\\|st.com'… | 通过 / 需复核（D14-new-011） |
| 检查维度 5 | 「来源可信度分级：OTA 升级 R05 实战」核对：A/B 级占比达标 | 是否满足「A/B 级占比达标」 | 命令 `grep -n 'RFC\\|docs.espressif\\|st.com'… | 通过 / 需复核（D14-new-011） |

## 时间窗口与预算（D14-new-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1340 token / 输出约 540 token | 按示例单价折算 USD 0.00105；种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -90 dBm，帧长 68 B，CRC16=0x5D24 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D14-new-011）

- **误区 1：** 把「引用社区截图当规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-011）。 纠正：无链接/无版本（记录 D14-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D14-new-011）。 纠正：把过时应用笔记当现行（记录 D14-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 无链接/无版本，必须保留失败输出与 diff（D14-new-011）。 纠正：把模型输出复制成事实（记录 D14-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5220 示例：帧长 68 B、CRC16=0x5D24、RSSI -90 dBm、退避 1 s、输入约 1340 token/输出约 540 token（示例单价折算 USD 0.00105） 仅作口径说明，上板需仪器与环境记录（D14-new-011）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D14-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-011）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D14-new-011）。

## 放行检查（D14-new-011）

- [ ] 每条关键事实有等级/链接（D14-new-011）
- [ ] A/B 级占比达标（D14-new-011）
- [ ] D 级仅作线索（D14-new-011）
- [ ] 复核日期记录（D14-new-011）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D14-new-011）
- [ ] 断网/断电注入后设备仍能回滚启动（D14-new-011）
- [ ] 已保存 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 的原始输出、退出码与版本/日期（2026-12-16）（D14-new-011）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D14-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-011）

## 关联阅读（D14-new-011）

- R05 配套深化页：[r05-deepen-011-source-grading-egress-offline.md](r05-deepen-011-source-grading-egress-offline.md)
- 同模块关联：[r05-010-verify-cross-source.md](r05-010-verify-cross-source.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与核验日期（D14-new-011）

以下来源用于「来源可信度分级：OTA 升级 R05 实战」R05 口径核对（记录 D14-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）
