---
title: "R05 专题：分支与 Worktree 协作策略（BLE GATT）"
description: "并行开发/多代理协作时的分支命名、worktree 隔离与合并顺序；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 +…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r05", "团队流程与治理", "新写", "ble-gatt", "topic/ble"]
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

# R05 专题：分支与 Worktree 协作策略（BLE GATT）

「R05 专题：分支与 Worktree 协作策略（BLE GATT）」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-new-004）。 本页按 分支与 Worktree 协作策略 组织：验收命令为 `git worktree list`，通过标准为「路径所有权清晰」，核验日期 2026-12-16；算例口径 种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911）。

## 本页信息卡：R05 专题：分支与 Worktree…（D16-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D16-new-004 |
| 主题焦点 | 并行开发/多代理协作时的分支命名、worktree 隔离与合并顺序；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 /… · 记录 D16-new-004 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D16-new-004 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D16-new-004 |
| 主验证命令 | `git worktree list` · 记录 D16-new-004 |
| 验收指标 | 路径所有权清晰 · 记录 D16-new-004 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D16-new-004 |

## 参数、时序与日志速查：R05 专题：分支与 Worktree…（D16-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D16-new-004） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-new-004 的版本、链接与复查周期 |

## 核验事实列表（D16-new-004）

- **事实 1：** 每个并行任务使用独立 worktree/分支，路径与文件所有权互斥，避免互相覆盖。（D16-new-004）
- **事实 2：** 分支命名含层/轮次/主题，提交信息说明产出与校验结果。（D16-new-004）
- **事实 3：** 合并前 rebase/校验冲突，跑全量链接/索引/质量门禁；冲突按所有权人裁决。（D16-new-004）
- **事实 4：** 禁止跨分支修改他人负责目录，临时文件不入库。（D16-new-004）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D16-new-004）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D16-new-004）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D16-new-004）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D16-new-004）
- **事实 9：** 并行开发/多代理协作时的分支命名、worktree 隔离与合并顺序：本页采用 BLE GATT/GAP 连接与通知 作为落地对象，示例值均标注条件（D16-new-004）
- **事实 10：** 种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911）（D16-new-004）

## 场景拆解与适用边界：R05 专题：分支与 Worktree…（D16-new-004）

本页 D16-new-004 处理「R05 专题：分支与 Worktree 协作策略（BLE GATT）」，对象锁定为 BLE GATT/GAP 连接与通知，方法以 分支与 Worktree 协作策略 为主线，先固定 种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911）。（记录 S6559-6651/1） 团队复用时把本页的检查清单和模板放入 BLE GATT/GAP 连接与通知 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S6559-6651/2）

围绕 D16-new-004，连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D16-new-004）；该条对应记录编号 S6559-6651。 工作底稿里应保留这一条：种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911）（D16-new-004）（D16-new-004 / S6559-6651）。 检查 D16-new-004 时不要漏掉：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；把它对应到编号 S6559-6651 的命令输出。

针对 分支与 Worktree 协作策略 的落地：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；把 D16-new-004 的判定结果写入 S6559-6651。 把上述事实落到 BLE GATT/GAP 连接与通知 场景：典型故障现象：连接后约 30 s 断开，最终以 `git worktree list` 输出复核（D16-new-004 / S6559-6651）（补充：见「R05 专题：分支与 Worktree 协作策略（BLE GATT）」）。 本页 S6559-6651 复算样例：0xDDEF（CRC16）、87 B 载荷、-54 dBm、16 s、1279/439 token、USD 0.000911，记录于 D16-new-004。

执行顺序采用单变量：先记录基线 `git worktree list`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「R05 专题：分支与 Worktree 协作策略（BLE GATT）」）。（记录 S6559-6651/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S6559-6651/4）

本页证据要求写明：典型故障现象：notify 不触发或丢包，并据此记录 S6559-6651。 从 BLE GATT/GAP 连接与通知 的观测点出发，日志样例：W (15320) bt: supervision timeout, reason=0x08；D16-new-004 的复跑结果记入 S6559-6651。 现场记录要点：多分支同时改同一文件产生冲突；填写时附上 D16-new-004 与编号 S6559-6651。 编号 S6559-6651（D16-new-004）的算例条件：CRC16=0xDDEF，帧长 87 B，信号 -54 dBm，重试退避 16 s，预算 1279+439 token（USD 0.000911）。

把「R05 专题：分支与 Worktree 协作策略（BLE GATT）」当作一次可复跑的小工程（D16-new-004）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用 分支与 Worktree 协作策略 固定变量。（记录 S6559-6651/5） 对 D16-new-004 的预算口径（S6559-6651）：输入 1279 token、输出 439 token、折算 USD 0.000911；伴随 0xDDEF/87 B/-54 dBm/16 s 的复算参数。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「R05 专题：分支与 Worktree 协作策略（BLE GATT）」）。（记录 S6559-6651/6）

在 D16-new-004 的证据表中补一行：worktree 已清理（编号 S6559-6651）。 执行 分支与 Worktree 协作策略 时注意：为每个任务建 worktree 并登记；最终由 D16-new-004 的清单核验（S6559-6651）。 将 每个并行任务使用独立 worktree/分支，路径与文件所有权互斥，避免互相覆盖。（D16-new-004） 列为 D16-new-004 的必填证据（编号 S6559-6651）。

## 核心操作要点（8 条）（D16-new-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `git worktree list` 的退出码/摘要，再决定是否修改配置或代码。 记录 D16-new-004：对象 BLE GATT/GAP 连接与通知，方法 分支与 Worktree 协作策略，验收命令 `git worktree list`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 branch-worktree-policy，来源锚点 Bluetooth SIG 规范页，算例/预算 种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D16-new-004：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D16-new-004：先执行 `git worktree list` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D16-new-004）：路径所有权清晰；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D16-new-004）：多分支同时改同一文件产生冲突；次级风险 未提交改动被覆盖。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D16-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `git worktree list` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D16-new-004）：下次重跑 `git worktree list`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D16-new-004）

以下命令按 BLE GATT/GAP 连接与通知 与 分支与 Worktree 协作策略 的路径改写后执行，输出与版本需保存到证据目录（记录 D16-new-004）。

```bash
git worktree list
git status --short && git diff --check
git log --oneline --decorate -5
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911）
sha256sum evidence_D16-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-new-004）

```json
{
  "topic": "branch-worktree-policy",
  "domain": "ble-gatt",
  "steps": [
    "划分文件所有权与路径边界。",
    "为每个任务建 worktree 并登记。"
  ],
  "checks": [
    "路径所有权清晰",
    "合并前全量校验通过",
    "冲突有裁决记录"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D16-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「R05 专题：分支与 Worktree 协作策略…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「R05 专题：分支与 Worktree 协作策略…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「R05 专题：分支与 Worktree 协作策略…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「R05 专题：分支与 Worktree 协作策略…」核对：路径所有权清晰 | 是否满足「路径所有权清晰」 | 命令 `git worktree list` 输出/日志 | 通过 / 需复核（D16-new-004） |
| 检查维度 5 | 「R05 专题：分支与 Worktree 协作策略…」核对：合并前全量校验通过 | 是否满足「合并前全量校验通过」 | 命令 `git worktree list` 输出/日志 | 通过 / 需复核（D16-new-004） |

## 资源与成本口径（D16-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1279 token / 输出约 439 token | 按示例单价折算 USD 0.000911；种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 87 B，CRC16=0xDDEF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D16-new-004）

- **误区 1：** 把「多分支同时改同一文件产生冲突」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-new-004）。 纠正：未提交改动被覆盖（记录 D16-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页 的适用版本/章节需与 BLE GATT/GAP 连接与通知 匹配（D16-new-004）。 纠正：合并后索引/链接失效（记录 D16-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 未提交改动被覆盖，必须保留失败输出与 diff（D16-new-004）。 纠正：worktree 残留占空间（记录 D16-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6559 示例：帧长 87 B、CRC16=0xDDEF、RSSI -54 dBm、退避 16 s、输入约 1279 token/输出约 439 token（示例单价折算 USD 0.000911） 仅作口径说明，上板需仪器与环境记录（D16-new-004）。 纠正：连接参数与手机策略不兼容导致监督超时（记录 D16-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-new-004）。 纠正：CCCD 没有写入或写入了错误句柄（记录 D16-new-004）。

## 核对清单（D16-new-004）

- [ ] 路径所有权清晰（D16-new-004）
- [ ] 合并前全量校验通过（D16-new-004）
- [ ] 冲突有裁决记录（D16-new-004）
- [ ] worktree 已清理（D16-new-004）
- [ ] 连接保持 10 min 无断开（D16-new-004）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D16-new-004）
- [ ] 已保存 `git worktree list` 的原始输出、退出码与版本/日期（2026-12-16）（D16-new-004）
- [ ] 已核对 Bluetooth SIG 规范页 的适用版本/章节并标注来源（D16-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-new-004）

## 参考与互链（D16-new-004）

- R05 配套深化页：[r05-deepen-004-branch-worktree-policy-cross-tool.md](r05-deepen-004-branch-worktree-policy-cross-tool.md)
- 同模块关联：[r05-009-vendor-evaluation.md](r05-009-vendor-evaluation.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 引用来源与核验（D16-new-004）

以下来源用于「R05 专题：分支与 Worktree 协作策略（BLE…」R05 口径核对（记录 D16-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-004）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-004）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-004）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-004）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-004）
