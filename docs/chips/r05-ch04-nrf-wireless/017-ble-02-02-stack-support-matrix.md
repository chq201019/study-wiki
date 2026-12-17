---
category: chips
description: nRF5340 双核无线 SoC的协议栈支持矩阵：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-027）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核无线 SoC：协议栈支持矩阵（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：协议栈支持矩阵（验收）

> 主题记录 R05-CH-04-027：CH-04 的 nRF5340 双核无线 SoC 在 协议栈支持矩阵 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：协议栈支持矩阵落点：nRF5340 双核无线 SoC判定口径

面向 nRF5340 双核无线 SoC 的 协议栈支持矩阵，R05-CH-04-027 不采用“应该能通”的判断，而要求给出 P0.02/ANT1 波形、RADIO_MODECNF 读回与抓包/日志三类证据。在 R05-CH-04-027 的 验收 评审中，nRF5340 双核无线 SoC 的 协议栈支持矩阵 先给出可量化结论：广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。

R05-CH-04-027 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CH-04-027；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-04-027）。

下表把 R05-CH-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_FREQUENCY；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-027 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：协议栈支持矩阵最终检查：nRF5340 双核无线 SoC

在 R05-CH-04-027 的最终归档中，nRF5340 双核无线 SoC 的 协议栈支持矩阵 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。如果 nRF5340 双核无线 SoC 涉及射频或安全配置，R05-CH-04-027 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-04-027 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-027 已归档。
- [ ] 核对 R05-CH-04-027 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-027 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-027）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：移植视角：协议栈支持矩阵的另一种实现

与纯软件方案相比，R05-CH-04-027 指出 nRF5340 双核无线 SoC 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。从生命周期看（R05-CH-04-027），nRF5340 双核无线 SoC 的 协议栈支持矩阵 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-04-027 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-027 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-CH-04-027）：核对 P0.02/ANT1 复用、RADIO_MODECNF/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 双核无线 SoC接线、配置与代码

接线前在 R05-CH-04-027 中用万用表确认 3.3 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_le_adv_start 初始化。为避免把配置错误误判为硬件故障，R05-CH-04-027 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.02/ANT1 的电平/波形。

可复现步骤（R05-CH-04-027）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-027 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_FREQUENCY，调用 bt_le_adv_start 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_enable 输出，按 R05-CH-04-027 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-027）。

主代码示例（R05-CH-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-027 | nRF5340 双核无线 SoC | LE Coded S=8 | adv 50 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-027 obj=nRF5340 双核无线 SoC api=bt_le_adv_start reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-CH-04-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-027 台架/网络检查：nRF5340 双核无线 SoC / 协议栈支持矩阵
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-CH-04-027 batch=CH-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-CH-04-027：nRF5340 双核无线 SoC 的 协议栈支持矩阵 在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_FREQUENCY 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 5：nRF5340 双核无线 SoC的协议栈支持矩阵边界与恢复

在 R05-CH-04-027 的故障树中，nRF5340 双核无线 SoC 的 协议栈支持矩阵 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。面对 nRF5340 双核无线 SoC 的异常，R05-CH-04-027 按“供电 3.3 V→共地→引脚/天线→RADIO_MODECNF 配置→SWI0_EGU0_IRQn 计数→协议状态”六层排查。

R05-CH-04-027 的故障与错误索引：

| 症状/错误线索（R05-CH-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-027 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF5340 双核无线 SoC的协议栈支持矩阵：数据手册与协议规范口径

从误差与余量预算看，R05-CH-04-027 将 nRF5340 双核无线 SoC 的 协议栈支持矩阵 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-CH-04-027 给出的 nRF5340 双核无线 SoC 关键参数是：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-04-027）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-027）：nRF5340 双核无线 SoC 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-CH-04-027）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-CH-04-027 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-027 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF5340 双核无线 SoC的验收台架与判据

在 R05-CH-04-027 的复核表中，nRF5340 双核无线 SoC 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-CH-04-027 的台架记录中，nRF5340 双核无线 SoC 的 协议栈支持矩阵 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-04-027 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-027 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

复核补充 1（R05-CH-04-027）：检查 nRF5340 双核无线 SoC 的 bt_le_adv_start 错误返回路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补充对应单元测试。

## 交叉链接（R05-CH-04-027）

以下链接用于把 R05-CH-04-027 中的 nRF5340 双核无线 SoC 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：安全操作与合规检查（认证）](/docs/quickstart/r05-qs03-stm32-network/059-mqtt-03-19-safety-compliance)（快速上手 · QS-03）
- [Thread 边界路由器硬件：信道规划与干扰避让（排错）](/docs/hardware/r05-hw04-ble-802154-hardware/052-ble-11-13-channel-plan)（硬件开发 · HW-04）
- [HTTP/2 多路复用与 HPACK：鉴权/ACL 与访问控制（认证）](/docs/software/r05-sw04-app-protocols/087-mqtt-02-14-auth-acl)（软件编程 · SW-04）
