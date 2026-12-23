---
title: "深化：引用落地与拒绝机制：BLE GATT 实战——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「引用落地与拒绝机制：BLE GATT 实战」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d10-knowledge-rag/r05-006-rag-citation-grounding.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 引用落地与拒绝机制：BLE GATT 实战——模型路由、上下文窗口与长日志

「深化：引用落地与拒绝机制：BLE GATT 实战——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-006）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72`，通过标准为「无答案问题拒答率达标」，核验日期 2026-12-16；算例口径种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732）。

## 输入与约束锚点：深化：引用落地与拒绝机制：BLE…（D10-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D10-deepen-006 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「引用落地与拒绝机制：BLE GATT 实战」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-006 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D10-deepen-006 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D10-deepen-006 |
| 主验证命令 | `python3 -m tools.rag_eval --suite no_answer --threshold 0.72` · 记录 D10-deepen-006 |
| 验收指标 | 无答案问题拒答率达标 · 记录 D10-deepen-006 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D10-deepen-006 |

## 故障现象与参数对照：深化：引用落地与拒绝机制：BLE GATT…（D10-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D10-deepen-006） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-006 的版本、链接与复查周期 |

## 事实与参数记录（D10-deepen-006）

- **事实 1：** 回答格式：结论 + 引用片段编号（文件/章节/行）+ 不确定性说明。（D10-deepen-006）
- **事实 2：** 检索 top-k 相关度低于阈值或无命中时返回 NEED_INFO，禁止用模型记忆补全。（D10-deepen-006）
- **事实 3：** 引用必须可点击定位到原文；不同来源冲突时列出并标注优先级。（D10-deepen-006）
- **事实 4：** 对价格/版本/许可/寄存器等易变事实额外要求 2026-12-16 之后的来源或标注未复核。（D10-deepen-006）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D10-deepen-006）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D10-deepen-006）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D10-deepen-006）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D10-deepen-006）
- **事实 9：** 强制 RAG 回答只基于检索片段并给引用，证据不足时拒答或要求补充：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D10-deepen-006）
- **事实 10：** 种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732）（D10-deepen-006）

## 适用场景与风险边界：深化：引用落地与拒绝机制：BLE…（D10-deepen-006）

围绕「深化：引用落地与拒绝机制：BLE GATT 实战——模型路由、上下文窗口与长日志」（记录 D10-deepen-006），工程对象是 BLE GATT/GAP 连接与通知，本轮用模型路由、上下文窗口与长日志把现象、证据与验收拆成可复跑步骤，种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732）。（记录 S0712-6532/1） 若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D10-deepen-006）。（记录 S0712-6532/2）

在 D10-deepen-006 的证据表中补一行：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024（编号 S0712-6532）。在 D10-deepen-006 的证据表中补一行：回答格式：结论 + 引用片段编号（文件/章节/行）+ 不确定性说明。（D10-deepen-006）（编号 S0712-6532）。检查 D10-deepen-006 时不要漏掉：引用必须可点击定位到原文；不同来源冲突时列出并标注优先级。（D10-deepen-006）；把它对应到编号 S0712-6532 的命令输出。

在 BLE GATT/GAP 连接与通知任务里，对价格/版本/许可/寄存器等易变事实额外要求 2026-12-16 之后的来源或标注未复核。（D10-deepen-006），随后用 D10-deepen-006/S0712-6532 的记录对照预期。结合 BLE GATT/GAP 连接与通知的现场条件，BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D10-deepen-006）；在 D10-deepen-006 中以 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72` 复验并登记 S0712-6532。本页 D10-deepen-006 的种子算例（S0712-6532）：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（USD 0.000732）。

把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「深化：引用落地与拒绝机制：BLE GATT 实战——模型路由、上下文窗口与长日志」）。（记录 S0712-6532/3） 验收以「无答案问题拒答率达标」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S0712-6532/4）

工作底稿里应保留这一条：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D10-deepen-006）（D10-deepen-006 / S0712-6532）。面向 BLE GATT/GAP 连接与通知，种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732）（D10-deepen-006）；若偏差超阈值，按 D10-deepen-006 的步骤回退（S0712-6532）。检查 D10-deepen-006 时不要漏掉：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；把它对应到编号 S0712-6532 的命令输出。记录 D10-deepen-006/S0712-6532 的示例参数：120 B 帧、0x7448 校验、-92 dBm、4 s 退避、1032/352 token（USD 0.000732）。

把「深化：引用落地与拒绝机制：BLE GATT 实战——模型路由、上下文窗口与长日志」当作一次可复跑的小工程（D10-deepen-006）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用模型路由、上下文窗口与长日志固定变量。（记录 S0712-6532/5） 对 D10-deepen-006 的预算口径（S0712-6532）：输入 1032 token、输出 352 token、折算 USD 0.000732；伴随 0x7448/120 B/-92 dBm/4 s 的复算参数。遗留项须写清影响范围、临时绕过方式与到期复查日；D10-deepen-006 记录不得只留结论。（记录 S0712-6532/6）

把以下内容写入 D10-deepen-006 的复现记录：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流（S0712-6532）。把上述事实落到 BLE GATT/GAP 连接与通知场景：典型故障现象：写特征返回 ATT 0x0D，最终以 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72` 输出复核（D10-deepen-006 / S0712-6532）。检查 D10-deepen-006 时不要漏掉：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；把它对应到编号 S0712-6532 的命令输出。

## 操作要点（8 条）（D10-deepen-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72` 的退出码/摘要，再决定是否修改配置或代码。记录 D10-deepen-006：对象 BLE GATT/GAP 连接与通知，方法模型路由、上下文窗口与长日志，验收命令 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 rag-citation-grounding-routing-context，来源锚点 Bluetooth SIG 规范页，算例/预算种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732） 仅用于说明计算口径。核验口径 D10-deepen-006：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D10-deepen-006：先执行 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D10-deepen-006）：无答案问题拒答率达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：无依据仍自信回答；次级风险：引用张冠李戴。两者都应写成反例/失败注入并加入回归集。反例记录（D10-deepen-006）：无依据仍自信回答；次级风险引用张冠李戴。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D10-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D10-deepen-006）：下次重跑 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D10-deepen-006）

以下命令按 BLE GATT/GAP 连接与通知与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-006）（补充：见「深化：引用落地与拒绝机制：BLE GATT 实战——模型路由、上下文窗口与长日志」）。

```bash
python3 -m tools.rag_eval --suite no_answer --threshold 0.72
python3 tools/citation_check.py answer.md sources.jsonl
grep -n 'NEED_INFO' answer.md
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732）
sha256sum evidence_D10-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-006）

```json
{
  "topic": "rag-citation-grounding",
  "domain": "ble-gatt",
  "steps": [
    "设置检索阈值与引用模板。",
    "在评估集中加入「无答案」问题检验拒答。"
  ],
  "checks": [
    "无答案问题拒答率达标",
    "引用 100% 可定位",
    "冲突来源明确列出"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D10-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：引用落地与拒绝机制：BLE GATT …」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：引用落地与拒绝机制：BLE GATT …」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：引用落地与拒绝机制：BLE GATT …」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：引用落地与拒绝机制：BLE GATT …」核对：无答案问题拒答率达标 | 是否满足「无答案问题拒答率达标」 | 命令 `python3 -m tools.rag_eval --suite no_answer… | 通过 / 需复核（D10-deepen-006） |
| 检查维度 5 | 「深化：引用落地与拒绝机制：BLE GATT …」核对：引用 100% 可定位 | 是否满足「引用 100% 可定位」 | 命令 `python3 -m tools.rag_eval --suite no_answer… | 通过 / 需复核（D10-deepen-006） |

## 成本与时间口径（D10-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1032 token / 输出约 352 token | 按示例单价折算 USD 0.000732；种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 120 B，CRC16=0x7448 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D10-deepen-006）

- **误区 1：** 把「无依据仍自信回答」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-006）。纠正：引用张冠李戴（记录 D10-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D10-deepen-006）。纠正：把旧版本来源当现行（记录 D10-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖引用张冠李戴，必须保留失败输出与 diff（D10-deepen-006）。纠正：忽略冲突来源（记录 D10-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 712 示例：帧长 120 B、CRC16=0x7448、RSSI -92 dBm、退避 4 s、输入约 1032 token/输出约 352 token（示例单价折算 USD 0.000732） 仅作口径说明，上板需仪器与环境记录（D10-deepen-006）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D10-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-006）。纠正：CCCD 没有写入或写入了错误句柄（记录 D10-deepen-006）。

## 签字前检查（D10-deepen-006）

- [ ] 无答案问题拒答率达标（D10-deepen-006）
- [ ] 引用 100% 可定位（D10-deepen-006）
- [ ] 冲突来源明确列出（D10-deepen-006）
- [ ] 易变事实带日期（D10-deepen-006）
- [ ] 连接保持 10 min 无断开（D10-deepen-006）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D10-deepen-006）
- [ ] 已保存 `python3 -m tools.rag_eval --suite no_answer --threshold 0.72` 的原始输出、退出码与版本/日期（2026-12-16）（D10-deepen-006）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D10-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-006）

## 关联阅读（D10-deepen-006）

- 基础页：[r05-006-rag-citation-grounding.md](r05-006-rag-citation-grounding.md)
- 同模块关联：[r05-deepen-002-rag-register-manual-index-handoff.md](r05-deepen-002-rag-register-manual-index-handoff.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 引用来源与核验（D10-deepen-006）

以下来源用于「深化：引用落地与拒绝机制：BLE GATT …」 口径核对（记录 D10-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-006）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-006）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-006）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-006）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-006）

---

**上一篇**：[RTOS 网络崩溃项目版本差异知识库指南——MCP 工具权限与数据外发](./r05-deepen-005-rag-version-diff-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型——团队席位、成本与退出迁移](./r05-deepen-007-rag-embedding-model-team-seat.md)
