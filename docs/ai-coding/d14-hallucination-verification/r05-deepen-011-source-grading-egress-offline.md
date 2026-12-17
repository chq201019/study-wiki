---
title: "深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「来源可信度分级：OTA 升级 R05 实战」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r05", "幻觉与事实核验", "深化", "r05-独立深化", "ota-update", "topic/ota"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d14-hallucination-verification/r05-011-source-grading.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退

「深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-deepen-011）。 本页按 网络出口、代理与离线回退 组织：验收命令为 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head`，通过标准为「每条关键事实有等级/链接」，核验日期 2026-12-16；算例口径 种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069）。

## 本页信息卡：深化：来源可信度分级：OTA 升级…（D14-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D14-deepen-011 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「来源可信度分级：OTA 升级 R05 实战」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-011 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D14-deepen-011 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D14-deepen-011 |
| 主验证命令 | `grep -n 'RFC\\|docs.espressif\\|st.com' page.md \| head` · 记录 D14-deepen-011 |
| 验收指标 | 每条关键事实有等级/链接 · 记录 D14-deepen-011 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D14-deepen-011 |

## 硬件/网络参数速查：深化：来源可信度分级：OTA 升级 R05…（D14-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D14-deepen-011） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-deepen-011 的版本、链接与复查周期 |

## 本页事实清单（D14-deepen-011）

- **事实 1：** A 级：官方标准（RFC/OASIS/Bluetooth Core/IEEE）、原厂数据手册/参考手册/勘误。（D14-deepen-011）
- **事实 2：** B 级：官方 SDK 源码/头文件/应用笔记与官方论坛工程师回复。（D14-deepen-011）
- **事实 3：** C 级：可复现实测（抓包/台架）与可复现脚本；D 级：社区博客/模型输出仅作线索。（D14-deepen-011）
- **事实 4：** 引用标注等级、版本/日期与链接；D 级不得作为唯一依据。（D14-deepen-011）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D14-deepen-011）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-deepen-011）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D14-deepen-011）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-deepen-011）
- **事实 9：** 为网络协议/芯片事实制定来源分级与引用规范（官方/源码/实测/社区）：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D14-deepen-011）
- **事实 10：** 种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069）（D14-deepen-011）

## 工程场景与边界条件：深化：来源可信度分级：OTA 升级…（D14-deepen-011）

把「深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退」当作一次可复跑的小工程（D14-deepen-011）：对象 无线 OTA 升级、签名与回滚，关键约束 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，并用 网络出口、代理与离线回退 固定变量。（记录 S5233-4329/1） 关键参数包括 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，寄存器/协议字段涉及 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S5233-4329/2）

在 D14-deepen-011 的证据表中补一行：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB（编号 S5233-4329）。 对 D14-deepen-011 的验收而言，补充 A/B 级来源与实测证据；核对通过后登记 S5233-4329。 在 D14-deepen-011 的核查（编号 S5233-4329）中，B 级：官方 SDK 源码/头文件/应用笔记与官方论坛工程师回复。（D14-deepen-011）。

另一条可核验信息：C 级：可复现实测（抓包/台架）与可复现脚本；D 级：社区博客/模型输出仅作线索。（D14-deepen-011）；它决定 无线 OTA 升级、签名与回滚 的排错顺序与回退点（D14-deepen-011 / S5233-4329）（补充：见「深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退」）。 结合 网络出口、代理与离线回退，ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D14-deepen-011）；若与预期不符，按 S5233-4329 回到原始证据定位（D14-deepen-011）。 示例值核对行（D14-deepen-011 / S5233-4329）：81 B、CRC16=0x8B21、-48 dBm、退避 8 s、token 1353/553、费用 USD 0.001069。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退」）。（记录 S5233-4329/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 无线 OTA 升级、签名与回滚 故障先读本页清单避免重复踩坑。（记录 S5233-4329/4）

工作底稿里应保留这一条：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚（补充：见「深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退」）。（D14-deepen-011）（D14-deepen-011 / S5233-4329）。 结合 网络出口、代理与离线回退，为网络协议/芯片事实制定来源分级与引用规范（官方/源码/实测/社区）：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D14-deepen-011）；若与预期不符，按 S5233-4329 回到原始证据定位（D14-deepen-011）。 在 D14-deepen-011 的证据表中补一行：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间（编号 S5233-4329）。 对 D14-deepen-011 的预算口径（S5233-4329）：输入 1353 token、输出 553 token、折算 USD 0.001069；伴随 0x8B21/81 B/-48 dBm/8 s 的复算参数。

页面 D14-deepen-011 以 无线 OTA 升级、签名与回滚 为中心，不做范围外改动；主线 网络出口、代理与离线回退，种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069）。（记录 S5233-4329/5） 记录 D14-deepen-011/S5233-4329 的示例参数：81 B 帧、0x8B21 校验、-48 dBm、8 s 退避、1353/553 token（USD 0.001069）。 完成后把本页 D14-deepen-011 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5233-4329/6）

在 D14-deepen-011 的核查（编号 S5233-4329）中，HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启。 把上述事实落到 无线 OTA 升级、签名与回滚 场景：典型故障现象：OTA 返回 HTTP 404/证书错误，最终以 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 输出复核（D14-deepen-011 / S5233-4329）。 检查 D14-deepen-011 时不要漏掉：典型故障现象：新固件启动崩溃后被回滚；把它对应到编号 S5233-4329 的命令输出。

## 落地步骤要点（8 条）（D14-deepen-011）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 的退出码/摘要，再决定是否修改配置或代码。 记录 D14-deepen-011：对象 无线 OTA 升级、签名与回滚，方法 网络出口、代理与离线回退，验收命令 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 source-grading-egress-offline，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069） 仅用于说明计算口径。 核验口径 D14-deepen-011：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D14-deepen-011：先执行 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D14-deepen-011）：每条关键事实有等级/链接；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D14-deepen-011）：引用社区截图当规范；次级风险 无链接/无版本。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D14-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D14-deepen-011）：下次重跑 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D14-deepen-011）

以下命令按 无线 OTA 升级、签名与回滚 与 网络出口、代理与离线回退 的路径改写后执行，输出与版本需保存到证据目录（记录 D14-deepen-011）（补充：见「深化：来源可信度分级：OTA 升级 R05 实战——网络出口、代理与离线回退」）。

```bash
grep -n 'RFC\|docs.espressif\|st.com' page.md | head
python3 tools/source_audit.py docs/network/ --min-grade B
curl -sI https://www.rfc-editor.org/rfc/rfc7252.html | head -3
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069）
sha256sum evidence_D14-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-deepen-011）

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

## 证据与判定表（D14-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：来源可信度分级：OTA 升级 R05…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：来源可信度分级：OTA 升级 R05…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：来源可信度分级：OTA 升级 R05…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：来源可信度分级：OTA 升级 R05…」核对：每条关键事实有等级/链接 | 是否满足「每条关键事实有等级/链接」 | 命令 `grep -n 'RFC\\|docs.espressif\\|st.com'… | 通过 / 需复核（D14-deepen-011） |
| 检查维度 5 | 「深化：来源可信度分级：OTA 升级 R05…」核对：A/B 级占比达标 | 是否满足「A/B 级占比达标」 | 命令 `grep -n 'RFC\\|docs.espressif\\|st.com'… | 通过 / 需复核（D14-deepen-011） |

## token/重试预算表（D14-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1353 token / 输出约 553 token | 按示例单价折算 USD 0.001069；种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 81 B，CRC16=0x8B21 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D14-deepen-011）

- **误区 1：** 把「引用社区截图当规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-deepen-011）。 纠正：无链接/无版本（记录 D14-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D14-deepen-011）。 纠正：把过时应用笔记当现行（记录 D14-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 无链接/无版本，必须保留失败输出与 diff（D14-deepen-011）。 纠正：把模型输出复制成事实（记录 D14-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5233 示例：帧长 81 B、CRC16=0x8B21、RSSI -48 dBm、退避 8 s、输入约 1353 token/输出约 553 token（示例单价折算 USD 0.001069） 仅作口径说明，上板需仪器与环境记录（D14-deepen-011）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D14-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-deepen-011）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D14-deepen-011）。

## 签字前检查（D14-deepen-011）

- [ ] 每条关键事实有等级/链接（D14-deepen-011）
- [ ] A/B 级占比达标（D14-deepen-011）
- [ ] D 级仅作线索（D14-deepen-011）
- [ ] 复核日期记录（D14-deepen-011）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D14-deepen-011）
- [ ] 断网/断电注入后设备仍能回滚启动（D14-deepen-011）
- [ ] 已保存 `grep -n 'RFC\|docs.espressif\|st.com' page.md | head` 的原始输出、退出码与版本/日期（2026-12-16）（D14-deepen-011）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D14-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-deepen-011）

## 关联阅读（D14-deepen-011）

- R05 基础页：[r05-011-source-grading.md](r05-011-source-grading.md)
- 同模块关联：[r05-deepen-006-verify-datasheet-citation-cross-tool.md](r05-deepen-006-verify-datasheet-citation-cross-tool.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与访问日期（D14-deepen-011）

以下来源用于「深化：来源可信度分级：OTA 升级 R05 实战——网络出口…」R05 口径核对（记录 D14-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-011）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-011）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-011）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-011）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-011）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-011）
