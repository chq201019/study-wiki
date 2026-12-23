---
title: "深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照"
description: "跨工具同任务对照：围绕「BLE GATT项目知识库权限隔离指南」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d10-knowledge-rag/r05-010-rag-access-control.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT项目知识库权限隔离指南——跨工具同任务对照

「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-010）。本页按跨工具同任务对照组织：验收命令为 `python3 tools/kb_acl.py check --user dev --query 'signing key'`，通过标准为「越权查询为空」，核验日期 2026-12-16；算例口径种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738）。

## 场景锚点与输入事实：深化：BLE GATT项目知识库权限隔离…（D10-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D10-deepen-010 |
| 主题焦点 | 跨工具同任务对照：围绕「BLE GATT项目知识库权限隔离指南」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-010 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D10-deepen-010 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D10-deepen-010 |
| 主验证命令 | `python3 tools/kb_acl.py check --user dev --query 'signing key'` · 记录 D10-deepen-010 |
| 验收指标 | 越权查询为空 · 记录 D10-deepen-010 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D10-deepen-010 |

## 关键字段与命令速查表：深化：BLE GATT项目知识库权限隔离指南…（D10-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D10-deepen-010） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-010 的版本、链接与复查周期 |

## 可核验事实清单（D10-deepen-010）

- **事实 1：** 索引文档打密级标签（公开/内部/机密），检索时强制按用户/角色过滤。（D10-deepen-010）
- **事实 2：** 含密钥、签名私钥、客户数据的文档不入库或先脱敏。（D10-deepen-010）
- **事实 3：** 多租户部署时向量库/缓存/日志隔离，避免相似度侧信道泄漏。（D10-deepen-010）
- **事实 4：** 访问日志记录查询者、查询与返回片段 ID，支持审计。（D10-deepen-010）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D10-deepen-010）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D10-deepen-010）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D10-deepen-010）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D10-deepen-010）
- **事实 9：** 按项目/密级/密钥隔离索引与检索，防止越权检索固件与密钥：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D10-deepen-010）
- **事实 10：** 种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738）（D10-deepen-010）

## 场景拆解与工程边界：深化：BLE GATT项目知识库权限隔离…（D10-deepen-010）

「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」是 D10-deepen-010 的核心记录：对象 BLE GATT/GAP 连接与通知，方法跨工具同任务对照，所有数值均标注来源/测试条件，种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738）。（记录 S1100-7926/1） 操作时先读 Bluetooth SIG 规范页的版本与章节，再对照本地 `python3 tools/kb_acl.py check --user dev --query 'signing key'` 输出；若结果不符，回到 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 检查配置差异。（记录 S1100-7926/2）

在 D10-deepen-010 的证据表中补一行：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024（编号 S1100-7926）。本页证据要求写明：实现检索前权限过滤与字段脱敏，并据此记录 S1100-7926。对 D10-deepen-010 的验收而言，索引文档打密级标签（公开/内部/机密），检索时强制按用户/角色过滤。（D10-deepen-010）；核对通过后登记 S1100-7926。

针对跨工具同任务对照的落地：含密钥、签名私钥、客户数据的文档不入库或先脱敏。（D10-deepen-010）；把 D10-deepen-010 的判定结果写入 S1100-7926。执行跨工具同任务对照时注意：访问日志记录查询者、查询与返回片段 ID，支持审计。（D10-deepen-010）；最终由 D10-deepen-010 的清单核验（S1100-7926）。记录 D10-deepen-010/S1100-7926 的示例参数：28 B 帧、0xE48C 校验、-40 dBm、1 s 退避、1420/260 token（USD 0.000738）。

执行顺序采用单变量：先记录基线 `python3 tools/kb_acl.py check --user dev --query 'signing key'`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」）。（记录 S1100-7926/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S1100-7926/4）

围绕 D10-deepen-010，BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D10-deepen-010）；该条对应记录编号 S1100-7926。面向 BLE GATT/GAP 连接与通知的交叉验证：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms（补充：见「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」）。（D10-deepen-010），与 S1100-7926 对应的日志/抓包时间窗一并归档（D10-deepen-010）。现场记录要点：种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738）（D10-deepen-010）；填写时附上 D10-deepen-010 与编号 S1100-7926。本页 S1100-7926 复算样例：0xE48C（CRC16）、28 B 载荷、-40 dBm、1 s、1420/260 token、USD 0.000738，记录于 D10-deepen-010。

本页 D10-deepen-010 处理「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」，对象锁定为 BLE GATT/GAP 连接与通知，方法以跨工具同任务对照为主线，先固定种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738）。（记录 S1100-7926/5） 记录 D10-deepen-010/S1100-7926 的示例参数：28 B 帧、0xE48C 校验、-40 dBm、1 s 退避、1420/260 token（USD 0.000738）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」）。（记录 S1100-7926/6）

记录 D10-deepen-010 的关键前提：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；对应 S1100-7926 的证据文件。在 BLE GATT/GAP 连接与通知任务里，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流，随后用 D10-deepen-010/S1100-7926 的记录对照预期。把以下内容写入 D10-deepen-010 的复现记录：典型故障现象：写特征返回 ATT 0x0D（S1100-7926）。

## 关键结论与口径（8 条）（D10-deepen-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/kb_acl.py check --user dev --query 'signing key'` 的退出码/摘要，再决定是否修改配置或代码。记录 D10-deepen-010：对象 BLE GATT/GAP 连接与通知，方法跨工具同任务对照，验收命令 `python3 tools/kb_acl.py check --user dev --query 'signing key'`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 rag-access-control-cross-tool，来源锚点 Bluetooth SIG 规范页，算例/预算种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D10-deepen-010：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D10-deepen-010：先执行 `python3 tools/kb_acl.py check --user dev --query 'signing key'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D10-deepen-010）：越权查询为空；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D10-deepen-010）：先检索后过滤导致侧信道；次级风险密级标签缺失默认可读。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738） 记录。边界记录（D10-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/kb_acl.py check --user dev --query 'signing key'` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D10-deepen-010）：下次重跑 `python3 tools/kb_acl.py check --user dev --query 'signing key'`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D10-deepen-010）

以下命令按 BLE GATT/GAP 连接与通知与跨工具同任务对照的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-010）（补充：见「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」）。

```bash
python3 tools/kb_acl.py check --user dev --query 'signing key'
grep -rn 'PRIVATE KEY' kb/raw/  # 应为 0
python3 tools/kb_audit.py --since 2026-12-01
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738）
sha256sum evidence_D10-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-010）

```json
{
  "topic": "rag-access-control",
  "domain": "ble-gatt",
  "steps": [
    "盘点文档密级与密钥泄漏风险。",
    "实现检索前权限过滤与字段脱敏。"
  ],
  "checks": [
    "越权查询为空",
    "机密文档未入库",
    "缓存隔离"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D10-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT项目知识库权限隔离指南——跨工…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT项目知识库权限隔离指南——跨工…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT项目知识库权限隔离指南——跨工…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT项目知识库权限隔离指南——跨工…」核对：越权查询为空 | 是否满足「越权查询为空」 | 命令 `python3 tools/kb_acl.py check --user dev… | 通过 / 需复核（D10-deepen-010） |
| 检查维度 5 | 「深化：BLE GATT项目知识库权限隔离指南——跨工…」核对：机密文档未入库 | 是否满足「机密文档未入库」 | 命令 `python3 tools/kb_acl.py check --user dev… | 通过 / 需复核（D10-deepen-010） |

## 成本与时间口径（D10-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1420 token / 输出约 260 token | 按示例单价折算 USD 0.000738；种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 28 B，CRC16=0xE48C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D10-deepen-010）

- **误区 1：** 把「先检索后过滤导致侧信道」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-010）。纠正：密级标签缺失默认可读（记录 D10-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D10-deepen-010）。纠正：缓存跨租户复用（记录 D10-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密级标签缺失默认可读，必须保留失败输出与 diff（D10-deepen-010）。纠正：审计日志无用户身份（记录 D10-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1100 示例：帧长 28 B、CRC16=0xE48C、RSSI -40 dBm、退避 1 s、输入约 1420 token/输出约 260 token（示例单价折算 USD 0.000738） 仅作口径说明，上板需仪器与环境记录（D10-deepen-010）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D10-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-010）。纠正：CCCD 没有写入或写入了错误句柄（记录 D10-deepen-010）。

## 验收检查清单（D10-deepen-010）

- [ ] 越权查询为空（D10-deepen-010）
- [ ] 机密文档未入库（D10-deepen-010）
- [ ] 缓存隔离（D10-deepen-010）
- [ ] 审计可追溯（D10-deepen-010）
- [ ] 连接保持 10 min 无断开（D10-deepen-010）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D10-deepen-010）
- [ ] 已保存 `python3 tools/kb_acl.py check --user dev --query 'signing key'` 的原始输出、退出码与版本/日期（2026-12-16）（D10-deepen-010）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D10-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-010）

## 延伸阅读（D10-deepen-010）

- 基础页：[r05-010-rag-access-control.md](r05-010-rag-access-control.md)
- 同模块关联：[r05-deepen-005-rag-version-diff-mcp-perm.md](r05-deepen-005-rag-version-diff-mcp-perm.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 引用来源与核验（D10-deepen-010）

以下来源用于「深化：BLE GATT项目知识库权限隔离指南——跨工具同任务对照」 口径核对（记录 D10-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-010）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-010）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-010）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-010）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-010）

---

**上一篇**：[专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归](./r05-deepen-009-rag-rerank-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：规范文档切分](./r06-001-spec-chunking.md)
