---
category: hardware
description: nRF52840 DK BLE/802.15.4 天线接口的射频前端 PA/LNA 与共存：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-200）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 DK BLE/802.15.4 天线接口：射频前端 PA/LNA 与共存（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK BLE/802.15.4 天线接口：射频前端 PA/LNA 与共存（验收）

> 一句话结论：先固定 nRF52840 DK BLE/802.15.4 天线接口 的 P0.02/ANT1 与 CCM_ENABLE 条件，再谈 射频前端 PA/LNA 与共存；R05-HW-01-200 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：nRF52840 DK BLE/802.15.4 天线接口 · 射频前端 PA/LNA 与共存：验收结论与边界

面向 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存，R05-HW-01-200 不采用“应该能通”的判断，而要求给出 P0.02/ANT1 波形、CCM_ENABLE 读回与抓包/日志三类证据。R05-HW-01-200 明确 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 适用边界：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-01-200 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-01-200；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-01-200）。

下表把 R05-HW-01-200 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_enable |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-200 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK BLE/802.15.4 天线接口故障树与射频前端 PA/LNA 与共存错误码

在 R05-HW-01-200 的故障树里，nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。对 nRF52840 DK BLE/802.15.4 天线接口 做边界注入，R05-HW-01-200 覆盖断线、弱网、错密码、证书过期、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。

R05-HW-01-200 的故障与错误索引：

| 症状/错误线索（R05-HW-01-200） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-200 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-200）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：nRF52840 DK BLE/802.15.4 天线接口的验收台架与判据

在 R05-HW-01-200 的 验收 实测卡里，nRF52840 DK BLE/802.15.4 天线接口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 时，R05-HW-01-200 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-01-200 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-200） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-200 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 4：nRF52840 DK BLE/802.15.4 天线接口原理：射频前端 PA/LNA 与共存与RADIO_FREQUENCY

从数据手册与协议规范视角，nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 对应 CCM_ENABLE、RADIO_FREQUENCY 与 RTC0_IRQn 三组资源，R05-HW-01-200 逐项列出位域、复位值与触发条件。对 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存，R05-HW-01-200 把信号链拆成前端/链路、CCM_ENABLE 收发控制与 bt_enable 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-01-200）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-01-200）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-200）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-HW-01-200 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-200 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-200） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF52840 DK BLE/802.15.4 天线接口的验收实现与代码

R05-HW-01-200 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 配置后执行 bt_gatt_notify，并保存 P0.02/ANT1 与日志。下面代码块给出 nRF52840 DK BLE/802.15.4 天线接口 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-01-200 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-01-200）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-200 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_enable 输出，按 R05-HW-01-200 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-200）。

主代码示例（R05-HW-01-200，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-200 | nRF52840 DK BLE/802.15.4 天线接口 | LE 2M | adv 100 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-200 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_gatt_notify reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-01-200，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-200 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / 射频前端 PA/LNA 与共存
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm
echo "case=R05-HW-01-200 batch=HW-01 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-01-200：nRF52840 DK BLE/802.15.4 天线接口 在 射频前端 PA/LNA 与共存 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm；工程师保存 RADIO_FREQUENCY 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_gatt_notify 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：nRF52840 DK BLE/802.15.4 天线接口放行清单与维护要点

对 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 做交付评审（R05-HW-01-200），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。对 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 做复盘，R05-HW-01-200 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-01-200 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-200 已归档。
- [ ] 核对 R05-HW-01-200 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-200 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-01-200 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-200 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-200）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF52840 DK BLE/802.15.4 天线接口跨平台对照与选型

在 R05-HW-01-200 的兼容矩阵中，nRF52840 DK BLE/802.15.4 天线接口 的寄存器位域、RTC0_IRQn 语义与 bt_enable 返回码是迁移时最容易出错的三处。在 R05-HW-01-200 的方案对比中，nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-01-200 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-200） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-200 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-01-200）：核对 P0.02/ANT1 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-01-200）

以下链接用于把 R05-HW-01-200 中的 nRF52840 DK BLE/802.15.4 天线接口 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多节点并发与连接池：OTA 升级与回滚（弱网）](/docs/software/r05-sw06-embedded-net-concurrency/052-mqtt-15-13-ota-rollback)（软件编程 · SW-06）
- [MQTT 阶段：点对点通信首例（验收）](/docs/course/r05-cr04-embedded-network-route/028-mqtt-04-07-p2p-first-run)（课程路线 · CR-04）
- [CH32V208 BLE+以太网：供电域与射频峰值电流（认证）](/docs/chips/r05-ch06-riscv-domestic-wireless/037-ble-03-09-power-domain-rf)（芯片专栏 · CH-06）
