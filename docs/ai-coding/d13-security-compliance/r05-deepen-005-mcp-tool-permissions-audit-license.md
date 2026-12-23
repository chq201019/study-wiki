---
title: "深化：BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「BLE GATT项目MCP 工具权限最小化指南」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-005-mcp-tool-permissions.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可

「深化：BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-005）。本页按审计证据、合规与许可组织：验收命令为 `python3 tools/mcp_perm.py audit --config mcp.json`，通过标准为「权限矩阵逐工具确认」，核验日期 2026-12-16；算例口径种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831）。

## 工程锚点表：深化：BLE GATT项目MCP…（D13-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D13-deepen-005 |
| 主题焦点 | 审计证据、合规与许可：围绕「BLE GATT项目MCP 工具权限最小化指南」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-005 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D13-deepen-005 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D13-deepen-005 |
| 主验证命令 | `python3 tools/mcp_perm.py audit --config mcp.json` · 记录 D13-deepen-005 |
| 验收指标 | 权限矩阵逐工具确认 · 记录 D13-deepen-005 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D13-deepen-005 |

## 故障现象与参数对照：深化：BLE GATT项目MCP…（D13-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D13-deepen-005） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-005 的版本、链接与复查周期 |

## 可核验事实（10 条）（D13-deepen-005）

- **事实 1：** 每个工具声明所需权限（文件只读/写、命令执行、网络域名、设备访问），默认拒绝未声明项。（D13-deepen-005）
- **事实 2：** 写操作/网络外发/固件烧录分离为独立工具并要求审批。（D13-deepen-005）
- **事实 3：** 工具输出视为不可信输入，防止提示注入驱动其他工具。（D13-deepen-005）
- **事实 4：** 记录调用者、参数摘要、结果状态与耗时，敏感参数脱敏。（D13-deepen-005）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D13-deepen-005）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D13-deepen-005）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D13-deepen-005）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D13-deepen-005）
- **事实 9：** 为 MCP 工具定义最小权限、审批与审计，防止越权读写与外发：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D13-deepen-005）
- **事实 10：** 种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831）（D13-deepen-005）

## 工程边界与上下文：深化：BLE GATT项目MCP…（D13-deepen-005）

把「深化：BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可」当作一次可复跑的小工程（D13-deepen-005）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用审计证据、合规与许可固定变量。（记录 S3642-1273/1） 如果 Bluetooth SIG 规范页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3642-1273/2）

本页证据要求写明：为 MCP 工具定义最小权限、审批与审计，防止越权读写与外发：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D13-deepen-005），并据此记录 S3642-1273。现场核对项（D13-deepen-005）：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，同时保留 S3642-1273 的原始输出。复核 D13-deepen-005 时逐字确认：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）（S3642-1273）。

另一条可核验信息：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D13-deepen-005 / S3642-1273）（补充：见「深化：BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可」）。面向 BLE GATT/GAP 连接与通知的交叉验证：典型故障现象：写特征返回 ATT 0x0D，与 S3642-1273 对应的日志/抓包时间窗一并归档（D13-deepen-005）。记录 D13-deepen-005/S3642-1273 的示例参数：50 B 帧、0x401A 校验、-52 dBm、4 s 退避、1162/402 token（USD 0.000831）。

事实依据来自 Bluetooth SIG 规范页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「深化：BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可」）。（记录 S3642-1273/3） 本页算例/预算口径：种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3642-1273/4）

检查 D13-deepen-005 时不要漏掉：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；把它对应到编号 S3642-1273 的命令输出。从风险控制角度，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；在 D13-deepen-005 中把它写成失败注入或回归用例（S3642-1273）。围绕 D13-deepen-005，命令执行工具可任意 shell；该条对应记录编号 S3642-1273。本页 D13-deepen-005 的种子算例（S3642-1273）：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（USD 0.000831）。

本页 D13-deepen-005 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕审计证据、合规与许可收集可验证证据，种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831）。（记录 S3642-1273/5） 本页 S3642-1273 复算样例：0x401A（CRC16）、50 B 载荷、-52 dBm、4 s、1162/402 token、USD 0.000831，记录于 D13-deepen-005。本页 D13-deepen-005 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3642-1273/6）

记录 D13-deepen-005 的关键前提：每个工具声明所需权限（文件只读/写、命令执行、网络域名、设备访问），默认拒绝未声明项。（D13-deepen-005）；对应 S3642-1273 的证据文件。面向 BLE GATT/GAP 连接与通知，工具输出视为不可信输入，防止提示注入驱动其他工具。（D13-deepen-005）；若偏差超阈值，按 D13-deepen-005 的步骤回退（S3642-1273）。对 D13-deepen-005 的验收而言，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D13-deepen-005）；核对通过后登记 S3642-1273。

## 落地步骤要点（8 条）（D13-deepen-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/mcp_perm.py audit --config mcp.json` 的退出码/摘要，再决定是否修改配置或代码。记录 D13-deepen-005：对象 BLE GATT/GAP 连接与通知，方法审计证据、合规与许可，验收命令 `python3 tools/mcp_perm.py audit --config mcp.json`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 mcp-tool-permissions-audit-license，来源锚点 Bluetooth SIG 规范页，算例/预算种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D13-deepen-005：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-deepen-005：先执行 `python3 tools/mcp_perm.py audit --config mcp.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D13-deepen-005）：权限矩阵逐工具确认；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D13-deepen-005）：读取文件工具泄露出密钥目录；次级风险命令执行工具可任意 shell。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D13-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D13-deepen-005）：下次重跑 `python3 tools/mcp_perm.py audit --config mcp.json`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D13-deepen-005）

以下命令按 BLE GATT/GAP 连接与通知与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-005）（补充：见「深化：BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可」）。

```bash
python3 tools/mcp_perm.py audit --config mcp.json
iptables -L -n -v | head -20
pytest tests/test_mcp_permissions.py -q
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831）
sha256sum evidence_D13-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-005）

```json
{
  "topic": "mcp-tool-permissions",
  "domain": "ble-gatt",
  "steps": [
    "梳理工具清单与最小权限矩阵。",
    "配置沙箱/审批/白名单。"
  ],
  "checks": [
    "权限矩阵逐工具确认",
    "越权/注入测试阻断",
    "写操作需审批"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D13-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT项目MCP 工具权限最小化指南…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT项目MCP 工具权限最小化指南…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT项目MCP 工具权限最小化指南…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT项目MCP 工具权限最小化指南…」核对：权限矩阵逐工具确认 | 是否满足「权限矩阵逐工具确认」 | 命令 `python3 tools/mcp_perm.py audit --config… | 通过 / 需复核（D13-deepen-005） |
| 检查维度 5 | 「深化：BLE GATT项目MCP 工具权限最小化指南…」核对：越权/注入测试阻断 | 是否满足「越权/注入测试阻断」 | 命令 `python3 tools/mcp_perm.py audit --config… | 通过 / 需复核（D13-deepen-005） |

## 资源与成本口径（D13-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1162 token / 输出约 402 token | 按示例单价折算 USD 0.000831；种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -52 dBm，帧长 50 B，CRC16=0x401A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-deepen-005）

- **误区 1：** 把「读取文件工具泄露出密钥目录」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-005）。纠正：命令执行工具可任意 shell（记录 D13-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D13-deepen-005）。纠正：提示注入调用外发工具（记录 D13-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖命令执行工具可任意 shell，必须保留失败输出与 diff（D13-deepen-005）。纠正：审批可被跳过（记录 D13-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3642 示例：帧长 50 B、CRC16=0x401A、RSSI -52 dBm、退避 4 s、输入约 1162 token/输出约 402 token（示例单价折算 USD 0.000831） 仅作口径说明，上板需仪器与环境记录（D13-deepen-005）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D13-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-005）。纠正：CCCD 没有写入或写入了错误句柄（记录 D13-deepen-005）。

## 验收核对表（D13-deepen-005）

- [ ] 权限矩阵逐工具确认（D13-deepen-005）
- [ ] 越权/注入测试阻断（D13-deepen-005）
- [ ] 写操作需审批（D13-deepen-005）
- [ ] 审计日志完整（D13-deepen-005）
- [ ] 连接保持 10 min 无断开（D13-deepen-005）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D13-deepen-005）
- [ ] 已保存 `python3 tools/mcp_perm.py audit --config mcp.json` 的原始输出、退出码与版本/日期（2026-12-16）（D13-deepen-005）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D13-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-005）

## 关联页面（D13-deepen-005）

- 基础页：[r05-005-mcp-tool-permissions.md](r05-005-mcp-tool-permissions.md)
- 同模块关联：[r05-deepen-010-ota-signing-key-automation.md](r05-deepen-010-ota-signing-key-automation.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与核验日期（D13-deepen-005）

以下来源用于「深化：BLE GATT项目MCP 工具权限最小化指南——审计证据…」 口径核对（记录 D13-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-005）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-005）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-005）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-005）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-005）

---

**上一篇**：[专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移](./r05-deepen-004-license-audit-network-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归](./r05-deepen-006-dependency-supply-chain-upgrade-regression.md)
