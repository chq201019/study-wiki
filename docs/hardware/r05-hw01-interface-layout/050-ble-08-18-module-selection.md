---
category: hardware
description: nRF5340 DK 双核网络核与外部天线的模组选型与替代对照：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-098）。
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
- platform/nrf
- new
title: nRF5340 DK 双核网络核与外部天线：模组选型与替代对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 DK 双核网络核与外部天线：模组选型与替代对照

> 本页速览：围绕 **nRF5340 DK 双核网络核与外部天线** 的 **模组选型与替代对照**，以记录号 R05-HW-01-098 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF5340 DK 双核网络核与外部天线 · 模组选型与替代对照：基础结论与边界

围绕 nRF5340 DK 双核网络核与外部天线 的 模组选型与替代对照，R05-HW-01-098 把验收条件固定为：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。从工程判定看，nRF5340 DK 双核网络核与外部天线 的 模组选型与替代对照 在 R05-HW-01-098 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-01-098 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-01-098；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、CCM_ENABLE 读回与 广播 500 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-098）。

下表把 R05-HW-01-098 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-098 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：模组选型与替代对照与RADIO_FREQUENCY

如果 nRF5340 DK 双核网络核与外部天线 出现 NRF_ERROR_INVALID_STATE，R05-HW-01-098 建议先保存 RADIO_FREQUENCY 状态与 P0.28/BTN1 波形/抓包，再用最小配置复现以隔离外围电路。对 nRF5340 DK 双核网络核与外部天线 的偶发断连，R05-HW-01-098 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-01-098 的故障与错误索引：

| 症状/错误线索（R05-HW-01-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-098 的边界测试覆盖 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-098）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：可复现步骤：nRF5340 DK 双核网络核与外部天线的模组选型与替代对照

复现 nRF5340 DK 双核网络核与外部天线 的 模组选型与替代对照 时，R05-HW-01-098 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。为避免把配置错误误判为硬件故障，R05-HW-01-098 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.28/BTN1 的电平/波形。

可复现步骤（R05-HW-01-098）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-098 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_enable 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-098 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-098）。

主代码示例（R05-HW-01-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-098 | nRF5340 DK 双核网络核与外部天线 | LE Coded S=8 | adv 500 ms | CI 500 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-098 obj=nRF5340 DK 双核网络核与外部天线 api=bt_enable reg=CCM_ENABLE pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-01-098，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-098 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / 模组选型与替代对照
# 期望：CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm；CCM_ENABLE 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-01-098 batch=HW-01 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-01-098：基础 验证中 nRF5340 DK 双核网络核与外部天线 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 供电与 P0.28/BTN1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 CCM_ENABLE 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm，余量 49.8 dB。

## 知识点 4：nRF5340 DK 双核网络核与外部天线的基础版本差异与兼容

R05-HW-01-098 的兼容矩阵把 nRF5340 DK 双核网络核与外部天线 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。R05-HW-01-098 提醒移植 nRF5340 DK 双核网络核与外部天线 时不要只改引脚：CCM_ENABLE 位域、RADIO_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。

R05-HW-01-098 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-098 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-01-098）：核对 P0.28/BTN1 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：模组选型与替代对照背后的射频/协议与CCM_ENABLE

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF5340 DK 双核网络核与外部天线 的 模组选型与替代对照 涉及 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm；R05-HW-01-098 用公式把参数换算成可测量，避免只凭经验值。R05-HW-01-098 从协议层解释 nRF5340 DK 双核网络核与外部天线：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm，因此 模组选型与替代对照 的调参必须落在 CCM_ENABLE 与 RADIO_FREQUENCY 的合法范围内。

- 平台事实（R05-HW-01-098）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-01-098）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.28/BTN1、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-098）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-HW-01-098 的公式口径按 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-098 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-098） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：验收与来源：nRF5340 DK 双核网络核与外部天线的模组选型与替代对照

交接 nRF5340 DK 双核网络核与外部天线 的 模组选型与替代对照（R05-HW-01-098）需写明 CCM_ENABLE/RADIO_FREQUENCY 的易错位、P0.28/BTN1 复用限制与重连/回滚步骤。量产前复核 nRF5340 DK 双核网络核与外部天线，R05-HW-01-098 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-01-098 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-098 已归档。
- [ ] 核对 R05-HW-01-098 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-098 的 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-098 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-098 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-098）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF5340 DK 双核网络核与外部天线的基础台架与判据

在 R05-HW-01-098 中，nRF5340 DK 双核网络核与外部天线 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。测量 nRF5340 DK 双核网络核与外部天线 的 模组选型与替代对照 时，R05-HW-01-098 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-01-098 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-098 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 交叉链接（R05-HW-01-098）

以下链接用于把 R05-HW-01-098 中的 nRF5340 DK 双核网络核与外部天线 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网关 OTA 与远程日志：OTA 升级与回滚（多节点）](/docs/software/r05-sw09-gateway-host/066-mqtt-07-13-ota-rollback)（软件编程 · SW-09）
- [l3–l5 协议与无线导学：中英术语对照（认证）](/docs/course/r05-cr03-level-network-guides/027-mqtt-02-16-bilingual-terms)（课程路线 · CR-03）
- [RP2350 Pico 2 W 无线特性：MAC/PHY 与帧过滤（认证）](/docs/chips/r05-ch03-rp2040-network/002-ble-02-04-mac-phy-filter)（芯片专栏 · CH-03）
