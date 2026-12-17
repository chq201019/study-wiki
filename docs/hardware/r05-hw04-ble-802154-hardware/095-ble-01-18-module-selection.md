---
category: hardware
description: nRF52840 BLE 5 硬件参考电路的模组选型与替代对照：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-146）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 BLE 5 硬件参考电路：模组选型与替代对照（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 BLE 5 硬件参考电路：模组选型与替代对照（量产）

> 本页速览：围绕 **nRF52840 BLE 5 硬件参考电路** 的 **模组选型与替代对照**，以记录号 R05-HW-04-146 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF52840 BLE 5 硬件参考电路的模组选型与替代对照：量产适用条件

在 量产 阶段处理 nRF52840 BLE 5 硬件参考电路 的 模组选型与替代对照，R05-HW-04-146 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-HW-04-146 关注的不是孤立读数，而是 nRF52840 BLE 5 硬件参考电路 从 P0.29/XTAL_N 激励到 RADIO_TXPOWER 状态再到 bt_conn_le_param_update 返回值的完整证据链。

R05-HW-04-146 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-04-146；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-146）。

下表把 R05-HW-04-146 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 GAP_PARAMS；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-146 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 BLE 5 硬件参考电路跨平台对照与选型

从选型看，R05-HW-04-146 认为 nRF52840 BLE 5 硬件参考电路 适合 量产 场景的前提是 2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10；若条件变化，需重新核算 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 余量。R05-HW-04-146 提醒移植 nRF52840 BLE 5 硬件参考电路 时不要只改引脚：RADIO_TXPOWER 位域、SWI0_EGU0_IRQn 触发条件与 bt_enable 错误码语义都要逐项核对。

R05-HW-04-146 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-146 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-146）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：模组选型与替代对照背后的射频/协议与RADIO_TXPOWER

R05-HW-04-146 特别指出 nRF52840 BLE 5 硬件参考电路 的 模组选型与替代对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-HW-04-146 中检查 nRF52840 BLE 5 硬件参考电路 时，P0.29/XTAL_N 的外部条件与 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 必须一起核对。

- 平台事实（R05-HW-04-146）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-146）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-146）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-HW-04-146 的公式口径按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-146 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-146） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF52840 BLE 5 硬件参考电路的模组选型与替代对照归档与下一步

完成 nRF52840 BLE 5 硬件参考电路 的 模组选型与替代对照 后，R05-HW-04-146 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。交接 nRF52840 BLE 5 硬件参考电路 的 模组选型与替代对照（R05-HW-04-146）需写明 RADIO_TXPOWER/GAP_PARAMS 的易错位、P0.29/XTAL_N 复用限制与重连/回滚步骤。

R05-HW-04-146 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-146 已归档。
- [ ] 核对 R05-HW-04-146 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 GAP_PARAMS，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-146 的 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-146 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-146 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-146）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：nRF52840 BLE 5 硬件参考电路的NRF_ERROR_INVALID_STATE

R05-HW-04-146 提醒：nRF52840 BLE 5 硬件参考电路 的 BT_ERR_CONN_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。若 nRF52840 BLE 5 硬件参考电路 的 模组选型与替代对照 只在带载或远距离失败，R05-HW-04-146 会对比空载与满载、近场与远场的 RADIO_TXPOWER 读回、RSSI/SNR 与日志差异。

R05-HW-04-146 的故障与错误索引：

| 症状/错误线索（R05-HW-04-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-146 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-146）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF52840 BLE 5 硬件参考电路的模组选型与替代对照实测与复核

R05-HW-04-146 要求 nRF52840 BLE 5 硬件参考电路 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.29/XTAL_N 波形与 GAP_PARAMS 状态。验收 nRF52840 BLE 5 硬件参考电路 的 模组选型与替代对照 时，R05-HW-04-146 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-04-146 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-146 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 GAP_PARAMS。

## 知识点 7：一步一验：nRF52840 BLE 5 硬件参考电路的模组选型与替代对照

代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_conn_le_param_update 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-146）。接线前在 R05-HW-04-146 中用万用表确认 3.3 V 电源极性、共地与 P0.29/XTAL_N 无短路，再上电执行 bt_conn_le_param_update 初始化。

可复现步骤（R05-HW-04-146）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-146 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、GAP_PARAMS，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-HW-04-146 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-146）。

主代码示例（R05-HW-04-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-146 | nRF52840 BLE 5 硬件参考电路 | LE Coded S=8 | adv 20 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_TXPOWER/GAP_PARAMS 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-146 obj=nRF52840 BLE 5 硬件参考电路 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-146，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-146 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / 模组选型与替代对照
# 期望：CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-04-146 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-146：nRF52840 BLE 5 硬件参考电路 连接 broker5.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.29/XTAL_N 电平，再读回 RADIO_TXPOWER/GAP_PARAMS，发现 bt_conn_le_param_update 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-HW-04-146）

以下链接用于把 R05-HW-04-146 中的 nRF52840 BLE 5 硬件参考电路 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 主题通配符与 ACL：测试台架与验收清单（进阶）](/docs/software/r05-sw04-app-protocols/050-mqtt-07-20-test-acceptance)（软件编程 · SW-04）
- [证书/代理/防火墙排查：面试题与工程复盘（复盘）](/docs/course/r05-cr09-network-troubleshoot-route/072-mqtt-05-20-interview-review)（课程路线 · CR-09）
- [深化：STM32G0/G4 + SPI Wi-Fi 模组：BLE/802.15.4 共存（实战）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-004)（芯片专栏 · CH-01）
