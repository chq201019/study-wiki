---
category: hardware
description: Thread 边界路由器硬件的天线净空与布局分区：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-217）。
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
- topic/thread
- thread
- topic/network
- network
- platform/nrf
- new
title: Thread 边界路由器硬件：天线净空与布局分区（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Thread 边界路由器硬件：天线净空与布局分区（验收）

> 一句话结论：先固定 Thread 边界路由器硬件 的 P0.28/BTN1 与 RADIO_FREQUENCY 条件，再谈 天线净空与布局分区；R05-HW-04-217 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：Thread 边界路由器硬件的天线净空与布局分区：验收适用条件

R05-HW-04-217 明确 Thread 边界路由器硬件 的 天线净空与布局分区 适用边界：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥；超出该边界时结论只作参考，必须按新条件复测。若只能保留一项验收证据，R05-HW-04-217 选择 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-04-217 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-04-217；对象：Thread 边界路由器硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-217）。

下表把 R05-HW-04-217 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 边界路由器硬件（HW-04）：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-217 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：Thread 边界路由器硬件的天线净空与布局分区

在 R05-HW-04-217 中比较 Thread 边界路由器硬件 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若将 Thread 边界路由器硬件 用于量产，R05-HW-04-217 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-04-217 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-217） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-217 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-217）：核对 P0.28/BTN1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Thread 边界路由器硬件原理与天线净空与布局分区机制

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 Thread 边界路由器硬件，R05-HW-04-217 先通过 bt_enable 初始化，再读回 RADIO_FREQUENCY 确认时钟、信道与安全配置真正生效。对于 Thread 边界路由器硬件，R05-HW-04-217 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.28/BTN1 的硬件电平和 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-04-217）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-217）：Thread 边界路由器硬件 必须同时核对 P0.28/BTN1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-217）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-217 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-217 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-217） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从RADIO_FREQUENCY到bt_enable：Thread 边界路由器硬件配置

下面代码块给出 Thread 边界路由器硬件 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-04-217 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。实现 Thread 边界路由器硬件 的 天线净空与布局分区 时（R05-HW-04-217），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_INVALID_STATE 写入日志。

可复现步骤（R05-HW-04-217）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-217 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-217 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-217）。

主代码示例（R05-HW-04-217，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-217 | Thread 边界路由器硬件 | LE 1M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-217 obj=Thread 边界路由器硬件 api=bt_enable reg=RADIO_FREQUENCY pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-04-217，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-217 台架/网络检查：Thread 边界路由器硬件 / 天线净空与布局分区
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-HW-04-217 batch=HW-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-04-217：Thread 边界路由器硬件 的 天线净空与布局分区 在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 5：Thread 边界路由器硬件的天线净空与布局分区：期望值、容差与实测位

在 R05-HW-04-217 的台架记录中，Thread 边界路由器硬件 的 天线净空与布局分区 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 Thread 边界路由器硬件 的 天线净空与布局分区 做稳定性测试，R05-HW-04-217 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-04-217 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-217） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-217 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 6：Thread 边界路由器硬件故障树与天线净空与布局分区错误码

当 Thread 边界路由器硬件 读数跳动或通信异常，R05-HW-04-217 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 是否越界。对 Thread 边界路由器硬件 的偶发断连，R05-HW-04-217 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-04-217 的故障与错误索引：

| 症状/错误线索（R05-HW-04-217） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-217 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-217）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：验收与来源：Thread 边界路由器硬件的天线净空与布局分区

验收 Thread 边界路由器硬件 时，R05-HW-04-217 至少检查 P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回、SWI0_EGU0_IRQn 计数、协议连接与日志/抓包五类证据。验收记录（R05-HW-04-217）需包含失败用例与恢复时间：Thread 边界路由器硬件 的 天线净空与布局分区 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-04-217 交付前逐项勾选：
- [ ] 确认 Thread 边界路由器硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-217 已归档。
- [ ] 核对 R05-HW-04-217 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-217 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-217 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-217 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-217）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 Thread 边界路由器硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-217）

以下链接用于把 R05-HW-04-217 中的 Thread 边界路由器硬件 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TLS 客户端与证书校验：协议帧格式与字段解析](/docs/software/r05-sw01-net-programming/145-mqtt-13-03-frame-parse)（软件编程 · SW-01）
- [l6–l7 系统与工程导学：安全/证书实验（实战）](/docs/course/r05-cr03-level-network-guides/006-mqtt-03-11-security-lab)（课程路线 · CR-03）
- [ESP32-H2 802.15.4/BLE 无线 SoC：射频寄存器与校准（实战）](/docs/chips/r05-ch02-esp-wireless/042-ble-07-03-rf-reg-calibration)（芯片专栏 · CH-02）
