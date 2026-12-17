---
title: "密钥泄露应急分诊：BLE GATT R05 实战"
description: "发现固件/日志/仓库中泄露 Wi-Fi 密码、MQTT token、TLS 私钥时的分级与处置；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r05", "安全、隐私与合规许可", "新写", "ble-gatt", "topic/ble"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 密钥泄露应急分诊：BLE GATT R05 实战

「密钥泄露应急分诊：BLE GATT R05 实战」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-new-001）。 本页按 密钥泄露应急分诊 组织：验收命令为 `git grep -nE 'BEGIN (RSA |EC )（补充：见「密钥泄露应急分诊：BLE GATT R05 实战」）?PRIVATE KEY|password.*='`，通过标准为「凭据已轮换并验证旧凭据失效」，核验日期 2026-12-16；算例口径 种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805）。

## 对象、参数与验收锚点：密钥泄露应急分诊：BLE GATT…（D13-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D13-new-001 |
| 主题焦点 | 发现固件/日志/仓库中泄露 Wi-Fi 密码、MQTT token、TLS 私钥时的分级与处置；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 /… · 记录 D13-new-001 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D13-new-001 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D13-new-001 |
| 主验证命令 | `git grep -nE 'BEGIN (RSA \|EC )?PRIVATE KEY\|password.*='` · 记录 D13-new-001 |
| 验收指标 | 凭据已轮换并验证旧凭据失效 · 记录 D13-new-001 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D13-new-001 |

## 协议字段与现象速查：密钥泄露应急分诊：BLE GATT R05…（D13-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D13-new-001） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-new-001 的版本、链接与复查周期 |

## 具体事实（10 项）（D13-new-001）

- **事实 1：** 先确认泄露范围：仓库历史、构建产物、日志归档、云端模型对话与 pcap。（D13-new-001）
- **事实 2：** 立即轮换对应密钥/凭据（Wi-Fi 密码、broker 账号、证书私钥），不要只删文件。（D13-new-001）
- **事实 3：** 检查是否有外发痕迹（网络日志、对象存储访问），保留证据并通知安全负责人。（D13-new-001）
- **事实 4：** 根因修复：密钥管理移出源码（NVS 加密/安全元件/KMS）、加提交前扫描与 hooks。（D13-new-001）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D13-new-001）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D13-new-001）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D13-new-001）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D13-new-001）
- **事实 9：** 发现固件/日志/仓库中泄露 Wi-Fi 密码、MQTT token、TLS 私钥时的分级与处置：本页采用 BLE GATT/GAP 连接与通知 作为落地对象，示例值均标注条件（D13-new-001）
- **事实 10：** 种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805）（D13-new-001）

## 对象拆解与边界：密钥泄露应急分诊：BLE GATT…（D13-new-001）

页面 D13-new-001 以 BLE GATT/GAP 连接与通知 为中心，不做范围外改动；主线 密钥泄露应急分诊，种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805）。（记录 S3241-3879/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S3241-3879/2）

记录 D13-new-001 的关键前提：立即轮换对应密钥/凭据（Wi-Fi 密码、broker 账号、证书私钥），不要只删文件。（D13-new-001）；对应 S3241-3879 的证据文件（补充：见「密钥泄露应急分诊：BLE GATT R05 实战」）。 记录 D13-new-001 的关键前提：根因修复：密钥管理移出源码（NVS 加密/安全元件/KMS）、加提交前扫描与 hooks。（D13-new-001）；对应 S3241-3879 的证据文件（补充：见「密钥泄露应急分诊：BLE GATT R05 实战」）。 复核 D13-new-001 时逐字确认：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D13-new-001）（S3241-3879）。

面向 BLE GATT/GAP 连接与通知 的交叉验证：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D13-new-001），与 S3241-3879 对应的日志/抓包时间窗一并归档（D13-new-001）。 针对 密钥泄露应急分诊 的落地：发现固件/日志/仓库中泄露 Wi-Fi 密码、MQTT token、TLS 私钥时的分级与处置：本页采用 BLE GATT/GAP 连接与通知 作为落地对象，示例值均标注条件（D13-new-001）；把 D13-new-001 的判定结果写入 S3241-3879。 记录 D13-new-001/S3241-3879 的示例参数：9 B 帧、0xA1D9 校验、-91 dBm、2 s 退避、761/481 token（USD 0.000805）。

执行顺序采用单变量：先记录基线 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S3241-3879/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3241-3879/4）

工作底稿里应保留这一条：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（D13-new-001 / S3241-3879）。 从风险控制角度，连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；在 D13-new-001 中把它写成失败注入或回归用例（S3241-3879）。 对 D13-new-001 而言，典型故障现象：连接后约 30 s 断开，这是后续判定与回归的依据（S3241-3879）。 编号 S3241-3879（D13-new-001）的算例条件：CRC16=0xA1D9，帧长 9 B，信号 -91 dBm，重试退避 2 s，预算 761+481 token（USD 0.000805）。

面向 BLE GATT/GAP 连接与通知 的「密钥泄露应急分诊：BLE GATT R05 实战」（D13-new-001）：先列 密钥泄露应急分诊 的输入/输出与判定阈值，再运行 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='` 对照结果。（记录 S3241-3879/5） 示例值核对行（D13-new-001 / S3241-3879）：9 B、CRC16=0xA1D9、-91 dBm、退避 2 s、token 761/481、费用 USD 0.000805。 本页算例/预算口径：种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3241-3879/6）

现场记录要点：典型故障现象：notify 不触发或丢包；填写时附上 D13-new-001 与编号 S3241-3879。 执行 密钥泄露应急分诊 时注意：日志样例：W (15320) bt: supervision timeout, reason=0x08；最终由 D13-new-001 的清单核验（S3241-3879）。 围绕 D13-new-001，忽略 git 历史与 CI 缓存；该条对应记录编号 S3241-3879。

## 操作要点（8 条）（D13-new-001）

1. **范围与完成定义。** 「密钥泄露应急分诊：BLE GATT R05 实战」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法 密钥泄露应急分诊，禁止把示例值当实测，任何范围外优化另立任务。 记录 D13-new-001：对象 BLE GATT/GAP 连接与通知，方法 密钥泄露应急分诊，验收命令 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。 本页输入标识 secret-leak-triage，来源锚点 Bluetooth SIG 规范页，算例/预算 种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。 核验口径 D13-new-001：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D13-new-001：先执行 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D13-new-001）：凭据已轮换并验证旧凭据失效；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：只删文件不轮换密钥；次级风险：忽略 git 历史与 CI 缓存。两者都应写成反例/失败注入并加入回归集。 反例记录（D13-new-001）：只删文件不轮换密钥；次级风险 忽略 git 历史与 CI 缓存。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805） 记录。 边界记录（D13-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D13-new-001）：下次重跑 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='`，更新来源日期与遗留项清单。

## 可执行示例与模板（D13-new-001）

以下命令按 BLE GATT/GAP 连接与通知 与 密钥泄露应急分诊 的路径改写后执行，输出与版本需保存到证据目录（记录 D13-new-001）（补充：见「密钥泄露应急分诊：BLE GATT R05 实战」）。

```bash
git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='
gitleaks detect --source . --report-format json --report-path leak.json 2>/dev/null || true
openssl x509 -in cert.pem -noout -serial -enddate
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805）
sha256sum evidence_D13-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-new-001）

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

## 风险与证据矩阵（D13-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「密钥泄露应急分诊：BLE GATT R05 实战」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「密钥泄露应急分诊：BLE GATT R05 实战」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「密钥泄露应急分诊：BLE GATT R05 实战」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「密钥泄露应急分诊：BLE GATT R05 实战」核对：凭据已轮换并验证旧凭据失效 | 是否满足「凭据已轮换并验证旧凭据失效」 | 命令 `git grep -nE 'BEGIN (RSA \|EC )?PRIVATE… | 通过 / 需复核（D13-new-001） |
| 检查维度 5 | 「密钥泄露应急分诊：BLE GATT R05 实战」核对：历史清理完成 | 是否满足「历史清理完成」 | 命令 `git grep -nE 'BEGIN (RSA \|EC )?PRIVATE… | 通过 / 需复核（D13-new-001） |

## 成本与时间口径（D13-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 761 token / 输出约 481 token | 按示例单价折算 USD 0.000805；种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -91 dBm，帧长 9 B，CRC16=0xA1D9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-new-001）

- **误区 1：** 把「只删文件不轮换密钥」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-new-001）。 纠正：忽略 git 历史与 CI 缓存（记录 D13-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页 的适用版本/章节需与 BLE GATT/GAP 连接与通知 匹配（D13-new-001）。 纠正：未检查云端对话/日志（记录 D13-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 忽略 git 历史与 CI 缓存，必须保留失败输出与 diff（D13-new-001）。 纠正：复盘无时间线与改进项（记录 D13-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3241 示例：帧长 9 B、CRC16=0xA1D9、RSSI -91 dBm、退避 2 s、输入约 761 token/输出约 481 token（示例单价折算 USD 0.000805） 仅作口径说明，上板需仪器与环境记录（D13-new-001）。 纠正：连接参数与手机策略不兼容导致监督超时（记录 D13-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-new-001）。 纠正：CCCD 没有写入或写入了错误句柄（记录 D13-new-001）。

## 验收检查清单（D13-new-001）

- [ ] 凭据已轮换并验证旧凭据失效（D13-new-001）
- [ ] 历史清理完成（D13-new-001）
- [ ] 扫描门禁上线（D13-new-001）
- [ ] 复盘记录完整（D13-new-001）
- [ ] 连接保持 10 min 无断开（D13-new-001）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D13-new-001）
- [ ] 已保存 `git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY|password.*='` 的原始输出、退出码与版本/日期（2026-12-16）（D13-new-001）
- [ ] 已核对 Bluetooth SIG 规范页 的适用版本/章节并标注来源（D13-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-new-001）

## 相关页面（D13-new-001）

- R05 配套深化页：[r05-deepen-001-secret-leak-triage-capture-perm.md](r05-deepen-001-secret-leak-triage-capture-perm.md)
- R05 原位补强原页：[r01-006-sbom.md](r01-006-sbom.md)
- 同模块关联：[r05-011-capture-compliance.md](r05-011-capture-compliance.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 引用来源与核验（D13-new-001）

以下来源用于「密钥泄露应急分诊：BLE GATT R05 实战」R05 口径核对（记录 D13-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-001）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-001）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-001）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-001）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-001）
