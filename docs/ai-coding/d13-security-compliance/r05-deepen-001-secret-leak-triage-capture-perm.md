---
title: "深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「密钥泄露应急分诊：BLE GATT 实战」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-001-secret-leak-triage.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱

「深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-001）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='`，通过标准为「凭据已轮换并验证旧凭据失效」，核验日期 2026-12-16；算例口径种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）。

## 对象、参数与验收锚点：深化：密钥泄露应急分诊：BLE GATT…（D13-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D13-deepen-001 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「密钥泄露应急分诊：BLE GATT 实战」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-001 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D13-deepen-001 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D13-deepen-001 |
| 主验证命令 | `git grep -nE 'BEGIN (RSA \|EC )?PRIVATE KEY\|password.*='` · 记录 D13-deepen-001 |
| 验收指标 | 凭据已轮换并验证旧凭据失效 · 记录 D13-deepen-001 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D13-deepen-001 |

## 硬件/网络参数速查：深化：密钥泄露应急分诊：BLE GATT…（D13-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D13-deepen-001） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-001 的版本、链接与复查周期 |

## 可核验事实清单（D13-deepen-001）

- **事实 1：** 先确认泄露范围：仓库历史、构建产物、日志归档、云端模型对话与 pcap。（D13-deepen-001）
- **事实 2：** 立即轮换对应密钥/凭据（Wi-Fi 密码、broker 账号、证书私钥），不要只删文件。（D13-deepen-001）
- **事实 3：** 检查是否有外发痕迹（网络日志、对象存储访问），保留证据并通知安全负责人。（D13-deepen-001）
- **事实 4：** 根因修复：密钥管理移出源码（NVS 加密/安全元件/KMS）、加提交前扫描与 hooks。（D13-deepen-001）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D13-deepen-001）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D13-deepen-001）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D13-deepen-001）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D13-deepen-001）
- **事实 9：** 发现固件/日志/仓库中泄露 Wi-Fi 密码、MQTT token、TLS 私钥时的分级与处置：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D13-deepen-001）
- **事实 10：** 种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）（D13-deepen-001）

## 对象拆解与边界：深化：密钥泄露应急分诊：BLE GATT…（D13-deepen-001）

页面 D13-deepen-001 面向需要交付结果的读者：核心是 BLE GATT/GAP 连接与通知的抓包/串口命令审批与沙箱，参数按 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节核对，种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）。（记录 S3254-2491/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S3254-2491/2）

围绕 D13-deepen-001，典型故障现象：连接后约 30 s 断开；该条对应记录编号 S3254-2491。工作底稿里应保留这一条：典型故障现象：notify 不触发或丢包（D13-deepen-001 / S3254-2491）。工作底稿里应保留这一条：日志样例：W (15320) bt: supervision timeout, reason=0x08（D13-deepen-001 / S3254-2491）。

执行抓包/串口命令审批与沙箱时注意：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；最终由 D13-deepen-001 的清单核验（S3254-2491）。结合抓包/串口命令审批与沙箱，凭据已轮换并验证旧凭据失效；若与预期不符，按 S3254-2491 回到原始证据定位（D13-deepen-001）。本页 S3254-2491 复算样例：0xCFD6（CRC16）、22 B 载荷、-49 dBm、16 s、774/494 token、USD 0.000825，记录于 D13-deepen-001。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱」）。（记录 S3254-2491/3） 本页算例/预算口径：种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3254-2491/4）

将清理历史与缓存（git filter-repo/对象存储） 列为 D13-deepen-001 的必填证据（编号 S3254-2491）。把上述事实落到 BLE GATT/GAP 连接与通知场景：立即轮换对应密钥/凭据（Wi-Fi 密码、broker 账号、证书私钥），不要只删文件。（D13-deepen-001），最终以 `git grep -nE 'BEGIN (RSA |EC )（补充：见「深化：密钥泄露应急分诊：BLE GATT  实战——抓包/串口命令审批与沙箱」）?PRIVATE KEY|password.*='` 输出复核（D13-deepen-001 / S3254-2491）（补充：见「深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱」）。对 D13-deepen-001 的验收而言，根因修复：密钥管理移出源码（NVS 加密/安全元件/KMS）、加提交前扫描与 hooks。（D13-deepen-001）；核对通过后登记 S3254-2491。本页 D13-deepen-001 的种子算例（S3254-2491）：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（USD 0.000825）。

D13-deepen-001 把「深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱」当作可验证工程：对象 BLE GATT/GAP 连接与通知，方法抓包/串口命令审批与沙箱，预算口径种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）。（记录 S3254-2491/5） 编号 S3254-2491（D13-deepen-001）的算例条件：CRC16=0xCFD6，帧长 22 B，信号 -49 dBm，重试退避 16 s，预算 774+494 token（USD 0.000825）。验收以「凭据已轮换并验证旧凭据失效」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S3254-2491/6）

现场核对项（D13-deepen-001）：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D13-deepen-001），同时保留 S3254-2491 的原始输出。在执行记录中补充：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms（补充：见「深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱」）。（D13-deepen-001），并由 D13-deepen-001 的验收清单核对（S3254-2491）。把以下内容写入 D13-deepen-001 的复现记录：种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）（D13-deepen-001）（S3254-2491）。

## 交付要点（8 条）（D13-deepen-001）

1. **范围与完成定义。** 「深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法抓包/串口命令审批与沙箱，禁止把示例值当实测，任何范围外优化另立任务。记录 D13-deepen-001：对象 BLE GATT/GAP 连接与通知，方法抓包/串口命令审批与沙箱，验收命令 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 secret-leak-triage-capture-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D13-deepen-001：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-deepen-001：先执行 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D13-deepen-001）：凭据已轮换并验证旧凭据失效；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D13-deepen-001）：只删文件不轮换密钥；次级风险忽略 git 历史与 CI 缓存。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D13-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D13-deepen-001）：下次重跑 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D13-deepen-001）

以下命令按 BLE GATT/GAP 连接与通知与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-001）（补充：见「深化：密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱」）。

```bash
git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='
gitleaks detect --source . --report-format json --report-path leak.json 2>/dev/null || true
openssl x509 -in cert.pem -noout -serial -enddate
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825）
sha256sum evidence_D13-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-001）

```json
{
  "topic": "secret-leak-triage",
  "domain": "ble-gatt",
  "steps": [
    "确认泄露类型与影响面。",
    "隔离并轮换凭据/证书，撤销旧 token。"
  ],
  "checks": [
    "凭据已轮换并验证旧凭据失效",
    "历史清理完成",
    "扫描门禁上线"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D13-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：密钥泄露应急分诊：BLE GATT …」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：密钥泄露应急分诊：BLE GATT …」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：密钥泄露应急分诊：BLE GATT …」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：密钥泄露应急分诊：BLE GATT …」核对：凭据已轮换并验证旧凭据失效 | 是否满足「凭据已轮换并验证旧凭据失效」 | 命令 `git grep -nE 'BEGIN (RSA \|EC)?PRIVATE… | 通过 / 需复核（D13-deepen-001） |
| 检查维度 5 | 「深化：密钥泄露应急分诊：BLE GATT …」核对：历史清理完成 | 是否满足「历史清理完成」 | 命令 `git grep -nE 'BEGIN (RSA \|EC)?PRIVATE… | 通过 / 需复核（D13-deepen-001） |

## 时间窗口与预算（D13-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 774 token / 输出约 494 token | 按示例单价折算 USD 0.000825；种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -49 dBm，帧长 22 B，CRC16=0xCFD6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-deepen-001）

- **误区 1：** 把「只删文件不轮换密钥」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-001）。纠正：忽略 git 历史与 CI 缓存（记录 D13-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D13-deepen-001）。纠正：未检查云端对话/日志（记录 D13-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略 git 历史与 CI 缓存，必须保留失败输出与 diff（D13-deepen-001）。纠正：复盘无时间线与改进项（记录 D13-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3254 示例：帧长 22 B、CRC16=0xCFD6、RSSI -49 dBm、退避 16 s、输入约 774 token/输出约 494 token（示例单价折算 USD 0.000825） 仅作口径说明，上板需仪器与环境记录（D13-deepen-001）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D13-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-001）。纠正：CCCD 没有写入或写入了错误句柄（记录 D13-deepen-001）。

## 放行检查（D13-deepen-001）

- [ ] 凭据已轮换并验证旧凭据失效（D13-deepen-001）
- [ ] 历史清理完成（D13-deepen-001）
- [ ] 扫描门禁上线（D13-deepen-001）
- [ ] 复盘记录完整（D13-deepen-001）
- [ ] 连接保持 10 min 无断开（D13-deepen-001）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D13-deepen-001）
- [ ] 已保存 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='` 的原始输出、退出码与版本/日期（2026-12-16）（D13-deepen-001）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D13-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-001）

## 相关页面（D13-deepen-001）

- 基础页：[r05-001-secret-leak-triage.md](r05-001-secret-leak-triage.md)
- 同模块关联：[r05-deepen-008-local-model-privacy-failure-postmortem.md](r05-deepen-008-local-model-privacy-failure-postmortem.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与访问日期（D13-deepen-001）

以下来源用于「深化：密钥泄露应急分诊：BLE GATT 实战——抓包…」 口径核对（记录 D13-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核](./r05-012-attack-surface-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存——MCP 工具权限与数据外](./r05-deepen-002-pcap-redaction-mcp-perm.md)
