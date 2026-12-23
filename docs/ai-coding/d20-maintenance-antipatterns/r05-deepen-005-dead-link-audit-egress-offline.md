---
title: "深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「OTA 升级项目文档死链与来源审计指南」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d20-maintenance-antipatterns/r05-005-dead-link-audit.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退

「深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-deepen-005）。本页按网络出口、代理与离线回退组织：验收命令为 `python3 tools/link_audit.py docs/ai-coding/ --external`，通过标准为「外链/内链检查记录」，核验日期 2026-12-16；算例口径种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762）。

## 事实与参数锚点：深化：OTA 升级项目文档死链与来源审计…（D20-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D20-deepen-005 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「OTA 升级项目文档死链与来源审计指南」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-005 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D20-deepen-005 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D20-deepen-005 |
| 主验证命令 | `python3 tools/link_audit.py docs/ai-coding/ --external` · 记录 D20-deepen-005 |
| 验收指标 | 外链/内链检查记录 · 记录 D20-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D20-deepen-005 |

## 关键字段与命令速查表：深化：OTA 升级项目文档死链与来源审计指南…（D20-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D20-deepen-005） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-deepen-005 的版本、链接与复查周期 |

## 核验事实列表（D20-deepen-005）

- **事实 1：** 区分 4xx/5xx/超时/重定向到无关页面，记录状态与检查时间。（D20-deepen-005）
- **事实 2：** 优先替换为官方稳定 URL；确无替代时标注存档链接与访问日期。（D20-deepen-005）
- **事实 3：** 内部相对链接也需检查（md/mdx 路径、锚点）。（D20-deepen-005）
- **事实 4：** 403 可能因反爬，保留记录并使用官方文档其他入口交叉验证。（D20-deepen-005）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D20-deepen-005）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D20-deepen-005）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D20-deepen-005）
- **事实 8：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D20-deepen-005）
- **事实 9：** 定期检查文档内链接与来源可达性，修复/替换失效链接：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D20-deepen-005）
- **事实 10：** 种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762）（D20-deepen-005）

## 问题背景与适用边界：深化：OTA 升级项目文档死链与来源审计…（D20-deepen-005）

D20-deepen-005 记录的对象为无线 OTA 升级、签名与回滚，主验证命令 `python3 tools/link_audit.py docs/ai-coding/ --external`；本文用网络出口、代理与离线回退组织事实、操作与反例，种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762）。（记录 S0732-5365/1） 把正常与异常现象都转为可判定条目，并保存到无线 OTA 升级、签名与回滚的证据目录；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…。（记录 S0732-5365/2）

记录 D20-deepen-005 的关键前提：HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启；对应 S0732-5365 的证据文件。在 D20-deepen-005 的核查（编号 S0732-5365）中，典型故障现象：OTA 返回 HTTP 404/证书错误。记录 D20-deepen-005 的关键前提：典型故障现象：新固件启动崩溃后被回滚；对应 S0732-5365 的证据文件。

在执行记录中补充：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff，并由 D20-deepen-005 的验收清单核对（S0732-5365）。结合网络出口、代理与离线回退，日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；若与预期不符，按 S0732-5365 回到原始证据定位（D20-deepen-005）。编号 S0732-5365（D20-deepen-005）的算例条件：CRC16=0xF61C，帧长 20 B，信号 -57 dBm，重试退避 4 s，预算 1052+372 token（USD 0.000762）。

若日志或抓包与预期不符，先复核 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D20-deepen-005）（补充：见「深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退」）。（记录 S0732-5365/3） 验收以「外链/内链检查记录」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S0732-5365/4）

复核 D20-deepen-005 时逐字确认：404/失效已修复或存档（S0732-5365）。在无线 OTA 升级、签名与回滚任务里，修复失效链接并记录替换原因，随后用 D20-deepen-005/S0732-5365 的记录对照预期。本页证据要求写明：优先替换为官方稳定 URL；确无替代时标注存档链接与访问日期。（D20-deepen-005），并据此记录 S0732-5365（补充：见「深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退」）。对 D20-deepen-005 的预算口径（S0732-5365）：输入 1052 token、输出 372 token、折算 USD 0.000762；伴随 0xF61C/20 B/-57 dBm/4 s 的复算参数。

页面 D20-deepen-005 以无线 OTA 升级、签名与回滚为中心，不做范围外改动；主线网络出口、代理与离线回退，种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762）。（记录 S0732-5365/5） 对 D20-deepen-005 的预算口径（S0732-5365）：输入 1052 token、输出 372 token、折算 USD 0.000762；伴随 0xF61C/20 B/-57 dBm/4 s 的复算参数。完成后把本页 D20-deepen-005 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S0732-5365/6）

在 D20-deepen-005 的证据表中补一行：403 可能因反爬，保留记录并使用官方文档其他入口交叉验证。（D20-deepen-005）（编号 S0732-5365）。在无线 OTA 升级、签名与回滚任务里，ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED（补充：见「深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退」）。（D20-deepen-005），随后用 D20-deepen-005/S0732-5365 的记录对照预期。本页证据要求写明：esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED（补充：见「深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退」）。（D20-deepen-005），并据此记录 S0732-5365（补充：见「深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退」）。

## 操作要点（8 条）（D20-deepen-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/link_audit.py docs/ai-coding/ --external` 的退出码/摘要，再决定是否修改配置或代码。记录 D20-deepen-005：对象无线 OTA 升级、签名与回滚，方法网络出口、代理与离线回退，验收命令 `python3 tools/link_audit.py docs/ai-coding/ --external`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 dead-link-audit-egress-offline，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762） 仅用于说明计算口径。核验口径 D20-deepen-005：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D20-deepen-005：先执行 `python3 tools/link_audit.py docs/ai-coding/ --external` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖外链/内链检查记录与异常路径；保留 `python3 tools/link_audit.py docs/ai-coding/ --external` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D20-deepen-005）：外链/内链检查记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D20-deepen-005）：只查首页不查深层链接；次级风险 404 直接删引用不换来源。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762） 记录。边界记录（D20-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D20-deepen-005）：下次重跑 `python3 tools/link_audit.py docs/ai-coding/ --external`，更新来源日期与遗留项清单。

## 可执行示例与模板（D20-deepen-005）

以下命令按无线 OTA 升级、签名与回滚与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D20-deepen-005）（补充：见「深化：OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退」）。

```bash
python3 tools/link_audit.py docs/ai-coding/ --external
python3 tools/link_audit.py docs/ai-coding/ --internal --strict
curl -sIL -m 15 <url> | grep -E 'HTTP/|location'
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762）
sha256sum evidence_D20-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-deepen-005）

```json
{
  "topic": "dead-link-audit",
  "domain": "ota-update",
  "steps": [
    "导出全站外链与内链。",
    "批量检查状态码与最终 URL。"
  ],
  "checks": [
    "外链/内链检查记录",
    "404/失效已修复或存档",
    "重定向指向相关内容"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D20-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：OTA 升级项目文档死链与来源审计指南——网络…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：OTA 升级项目文档死链与来源审计指南——网络…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：OTA 升级项目文档死链与来源审计指南——网络…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：OTA 升级项目文档死链与来源审计指南——网络…」核对：外链/内链检查记录 | 是否满足「外链/内链检查记录」 | 命令 `python3 tools/link_audit.py docs/ai-coding/… | 通过 / 需复核（D20-deepen-005） |
| 检查维度 5 | 「深化：OTA 升级项目文档死链与来源审计指南——网络…」核对：404/失效已修复或存档 | 是否满足「404/失效已修复或存档」 | 命令 `python3 tools/link_audit.py docs/ai-coding/… | 通过 / 需复核（D20-deepen-005） |

## 资源与成本口径（D20-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1052 token / 输出约 372 token | 按示例单价折算 USD 0.000762；种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 20 B，CRC16=0xF61C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D20-deepen-005）

- **误区 1：** 把「只查首页不查深层链接」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-deepen-005）。纠正：404 直接删引用不换来源（记录 D20-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D20-deepen-005）。纠正：内链锚点错误（记录 D20-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 404 直接删引用不换来源，必须保留失败输出与 diff（D20-deepen-005）。纠正：403 当已失效误删（记录 D20-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 732 示例：帧长 20 B、CRC16=0xF61C、RSSI -57 dBm、退避 4 s、输入约 1052 token/输出约 372 token（示例单价折算 USD 0.000762） 仅作口径说明，上板需仪器与环境记录（D20-deepen-005）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D20-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-deepen-005）。纠正：HTTPS 服务器证书/时间校验失败（记录 D20-deepen-005）。

## 验收核对表（D20-deepen-005）

- [ ] 外链/内链检查记录（D20-deepen-005）
- [ ] 404/失效已修复或存档（D20-deepen-005）
- [ ] 重定向指向相关内容（D20-deepen-005）
- [ ] 月度复查（D20-deepen-005）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D20-deepen-005）
- [ ] 断网/断电注入后设备仍能回滚启动（D20-deepen-005）
- [ ] 已保存 `python3 tools/link_audit.py docs/ai-coding/ --external` 的原始输出、退出码与版本/日期（2026-12-16）（D20-deepen-005）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D20-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-deepen-005）

## 延伸阅读（D20-deepen-005）

- 基础页：[r05-005-dead-link-audit.md](r05-005-dead-link-audit.md)
- 同模块关联：[r05-deepen-004-api-deprecation-handoff.md](r05-deepen-004-api-deprecation-handoff.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与核验日期（D20-deepen-005）

以下来源用于「深化：OTA 升级项目文档死链与来源审计指南——网络出口…」 口径核对（记录 D20-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-005）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-005）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-005）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-005）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-005）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-005）

---

**上一篇**：[专题：API 弃用与迁移（LwIP/TCP）——团队交接与知识沉淀](./r05-deepen-004-api-deprecation-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与](./r05-deepen-006-stale-price-license-capture-perm.md)
