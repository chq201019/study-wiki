---
title: "深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「BLE GATT/GAP 连接与通知场景下的寄存器手册索引」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d10-knowledge-rag/r05-002-rag-register-manual-index.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀

「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-002）。本页按团队交接与知识沉淀组织：验收命令为 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`，通过标准为「型号过滤生效」，核验日期 2026-12-16；算例口径种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）。

## 输入与约束锚点：深化：BLE GATT/GAP…（D10-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D10-deepen-002 |
| 主题焦点 | 团队交接与知识沉淀：围绕「BLE GATT/GAP 连接与通知场景下的寄存器手册索引」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-002 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D10-deepen-002 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D10-deepen-002 |
| 主验证命令 | `pdftotext -layout stm32g4_rm0440.pdf - \| grep -n 'ADC_CR' \| head` · 记录 D10-deepen-002 |
| 验收指标 | 型号过滤生效 · 记录 D10-deepen-002 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D10-deepen-002 |

## 协议参数与错误码速查：深化：BLE GATT/GAP…（D10-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D10-deepen-002） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-002 的版本、链接与复查周期 |

## 事实与参数记录（D10-deepen-002）

- **事实 1：** 寄存器表按（型号, 外设, 寄存器, 地址）建结构化索引，同时保留原文页/章节。（D10-deepen-002）
- **事实 2：** 位域表要保留 bit 范围、名称、访问类型与复位值，解析失败标记人工复核。（D10-deepen-002）
- **事实 3：** 不同型号手册分开索引，检索时强制过滤型号，防止地址串用。（D10-deepen-002）
- **事实 4：** 答案必须带手册名/版本/章节，并提示以最新勘误为准。（D10-deepen-002）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D10-deepen-002）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D10-deepen-002）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D10-deepen-002）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D10-deepen-002）
- **事实 9：** 索引数据手册/参考手册中的寄存器表、位域与复位值，按型号隔离：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D10-deepen-002）
- **事实 10：** 种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）（D10-deepen-002）

## 对象拆解与边界：深化：BLE GATT/GAP…（D10-deepen-002）

阅读「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」（D10-deepen-002）前先确认 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按团队交接与知识沉淀收集证据并运行 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`。（记录 S0324-5084/1） 如果 Bluetooth SIG 规范页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S0324-5084/2）

记录 D10-deepen-002 的关键前提：不同型号手册分开索引，检索时强制过滤型号，防止地址串用。（D10-deepen-002）；对应 S0324-5084 的证据文件。复核清单第 D10-deepen-002 项：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D10-deepen-002）（编号 S0324-5084）。工作底稿里应保留这一条：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D10-deepen-002）（D10-deepen-002 / S0324-5084）。

面向 BLE GATT/GAP 连接与通知的交叉验证：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms（补充：见「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」）。（D10-deepen-002），与 S0324-5084 对应的日志/抓包时间窗一并归档（D10-deepen-002）。面向 BLE GATT/GAP 连接与通知的交叉验证：种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）（D10-deepen-002），与 S0324-5084 对应的日志/抓包时间窗一并归档（D10-deepen-002）。编号 S0324-5084（D10-deepen-002）的算例条件：CRC16=0x0404，帧长 92 B，信号 -89 dBm，重试退避 16 s，预算 644+444 token（USD 0.000726）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」）。（记录 S0324-5084/3） 完成后把本页 D10-deepen-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S0324-5084/4）

围绕 D10-deepen-002，GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；该条对应记录编号 S0324-5084。另一条可核验信息：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D10-deepen-002 / S0324-5084）（补充：见「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」）。把以下内容写入 D10-deepen-002 的复现记录：典型故障现象：写特征返回 ATT 0x0D（S0324-5084）。本页 S0324-5084 复算样例：0x0404（CRC16）、92 B 载荷、-89 dBm、16 s、644/444 token、USD 0.000726，记录于 D10-deepen-002。

页面 D10-deepen-002 以 BLE GATT/GAP 连接与通知为中心，不做范围外改动；主线团队交接与知识沉淀，种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）。（记录 S0324-5084/5） 记录 D10-deepen-002/S0324-5084 的示例参数：92 B 帧、0x0404 校验、-89 dBm、16 s 退避、644/444 token（USD 0.000726）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」）。（记录 S0324-5084/6）

检查 D10-deepen-002 时不要漏掉：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；把它对应到编号 S0324-5084 的命令输出。从 BLE GATT/GAP 连接与通知的观测点出发，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；D10-deepen-002 的复跑结果记入 S0324-5084。复核清单第 D10-deepen-002 项：建结构化寄存器库+全文索引（编号 S0324-5084）。

## 交付要点（8 条）（D10-deepen-002）

1. **范围与完成定义。** 处理「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」时先固定完成定义：以 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 复跑并满足「型号过滤生效」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D10-deepen-002：对象 BLE GATT/GAP 连接与通知，方法团队交接与知识沉淀，验收命令 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 rag-register-manual-index-handoff，来源锚点 Bluetooth SIG 规范页，算例/预算种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726） 仅用于说明计算口径。核验口径 D10-deepen-002：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D10-deepen-002：先执行 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖型号过滤生效与异常路径；保留 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D10-deepen-002）：型号过滤生效；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D10-deepen-002）：型号混用返回错误地址；次级风险位域表解析错位。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D10-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D10-deepen-002）：下次重跑 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D10-deepen-002）

以下命令按 BLE GATT/GAP 连接与通知与团队交接与知识沉淀的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-002）（补充：见「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀」）。

```bash
pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head
python3 tools/reg_index.py --model stm32g4 --periph ADC --reg ADC_CR
python3 -m tools.rag_eval --suite register --topk 5
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）
sha256sum evidence_D10-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-002）

```json
{
  "topic": "rag-register-manual-index",
  "domain": "ble-gatt",
  "steps": [
    "提取 PDF 表格与标题，按芯片型号分区。",
    "建结构化寄存器库+全文索引。"
  ],
  "checks": [
    "型号过滤生效",
    "寄存器抽样一致",
    "无结果明确拒答"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D10-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知场景下的寄…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知场景下的寄…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知场景下的寄…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知场景下的寄…」核对：型号过滤生效 | 是否满足「型号过滤生效」 | 命令 `pdftotext -layout stm32g4_rm0440.pdf - \|… | 通过 / 需复核（D10-deepen-002） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知场景下的寄…」核对：寄存器抽样一致 | 是否满足「寄存器抽样一致」 | 命令 `pdftotext -layout stm32g4_rm0440.pdf - \|… | 通过 / 需复核（D10-deepen-002） |

## 预算与权限边界表（D10-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 644 token / 输出约 444 token | 按示例单价折算 USD 0.000726；种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -89 dBm，帧长 92 B，CRC16=0x0404 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D10-deepen-002）

- **误区 1：** 把「型号混用返回错误地址」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-002）。纠正：位域表解析错位（记录 D10-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D10-deepen-002）。纠正：旧手册版本未标注（记录 D10-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖位域表解析错位，必须保留失败输出与 diff（D10-deepen-002）。纠正：没有结果时编造寄存器（记录 D10-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726） 仅作口径说明，上板需仪器与环境记录（D10-deepen-002）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D10-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-002）。纠正：CCCD 没有写入或写入了错误句柄（记录 D10-deepen-002）。

## 验收检查清单（D10-deepen-002）

- [ ] 型号过滤生效（D10-deepen-002）
- [ ] 寄存器抽样一致（D10-deepen-002）
- [ ] 无结果明确拒答（D10-deepen-002）
- [ ] 答案附章节/版本（D10-deepen-002）
- [ ] 连接保持 10 min 无断开（D10-deepen-002）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D10-deepen-002）
- [ ] 已保存 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 的原始输出、退出码与版本/日期…（D10-deepen-002）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D10-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-002）

## 参考与互链（D10-deepen-002）

- 基础页：[r05-002-rag-register-manual-index.md](r05-002-rag-register-manual-index.md)
- 同模块关联：[r05-deepen-009-rag-rerank-upgrade-regression.md](r05-deepen-009-rag-rerank-upgrade-regression.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与访问日期（D10-deepen-002）

以下来源用于「深化：BLE GATT/GAP 连接与通知场景下的寄存器手册索引…」 口径核对（记录 D10-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-002）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-002）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-002）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-002）

---

**上一篇**：[协议规范切块策略：RTOS 网络崩溃实战——自动化脚本与批处理](./r05-deepen-001-rag-protocol-spec-chunking-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退](./r05-deepen-003-rag-pcap-log-retrieval-egress-offline.md)
