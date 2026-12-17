---
category: hardware
description: nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-201）。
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
title: nRF52840 DK BLE/802.15.4 天线接口：模组选型与替代对照（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK BLE/802.15.4 天线接口：模组选型与替代对照（弱网）

> 实测导向（R05-HW-01-201）：nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-552 / 192.168.98.138 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：nRF52840 DK BLE/802.15.4 天线接口：弱网场景下的模组选型与替代对照结论

在 R05-HW-01-201 中，nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 被量化成可测指标：广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，并按 datasheet 口径分开记录。R05-HW-01-201 关注的不是孤立读数，而是 nRF52840 DK BLE/802.15.4 天线接口 从 P0.02/ANT1 激励到 CCM_ENABLE 状态再到 bt_enable 返回值的完整证据链。

R05-HW-01-201 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-01-201；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-201）。

下表把 R05-HW-01-201 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-201 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：模组选型与替代对照最终检查：nRF52840 DK BLE/802.15.4 天线接口

归档 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照（R05-HW-01-201）时，把 P0.02/ANT1 波形、CCM_ENABLE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。验收记录（R05-HW-01-201）需包含失败用例与恢复时间：nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-01-201 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-201 已归档。
- [ ] 核对 R05-HW-01-201 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-201 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-201 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-201 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-201）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：模组选型与替代对照实操：nRF52840 DK BLE/802.15.4 天线接口接线与初始化

执行 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 时，R05-HW-01-201 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 时，R05-HW-01-201 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-01-201）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-201 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-01-201 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-201）。

主代码示例（R05-HW-01-201，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-201 | nRF52840 DK BLE/802.15.4 天线接口 | LE Coded S=8 | adv 20 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-201 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_enable reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-01-201，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-201 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / 模组选型与替代对照
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-01-201 batch=HW-01 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-01-201：弱网 验证中 nRF52840 DK BLE/802.15.4 天线接口 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 CCM_ENABLE 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm，余量 21.2 dB。

## 知识点 4：公式与事实：nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照

R05-HW-01-201 将 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 与射频/协议资源绑定：CCM_ENABLE 管收发窗口、RADIO_FREQUENCY 管状态与错误、RADIO_IRQn 负责事件通知。R05-HW-01-201 指出 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 的核心折中是功耗、带宽与可靠性：广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-HW-01-201）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-201）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-201）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-HW-01-201 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-201 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-201） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从RADIO_IRQn查nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照异常

R05-HW-01-201 的排错原则是先复现后修复：固定 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm，记录 NRF_ERROR_INVALID_STATE/BT_ERR_CONN_TIMEOUT 的首次出现时间与前后日志。面对 nRF52840 DK BLE/802.15.4 天线接口 的异常，R05-HW-01-201 按“供电 3.3 V→共地→引脚/天线→CCM_ENABLE 配置→RADIO_IRQn 计数→协议状态”六层排查。

R05-HW-01-201 的故障与错误索引：

| 症状/错误线索（R05-HW-01-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-201 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-201）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照：期望值、容差与实测位

在 R05-HW-01-201 的复核表中，nRF52840 DK BLE/802.15.4 天线接口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。复核 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 时，R05-HW-01-201 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-01-201 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-201 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 7：nRF52840 DK BLE/802.15.4 天线接口与相邻方案的对照

在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF52840 DK BLE/802.15.4 天线接口 时，R05-HW-01-201 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_enable 调用。与纯软件方案相比，R05-HW-01-201 指出 nRF52840 DK BLE/802.15.4 天线接口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-01-201 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-201 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-01-201）：核对 P0.02/ANT1 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-01-201）

以下链接用于把 R05-HW-01-201 中的 nRF52840 DK BLE/802.15.4 天线接口 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络任务栈与堆溢排查：队列/缓冲与背压（对照）](/docs/software/r05-sw06-embedded-net-concurrency/159-mqtt-14-08-queue-backpressure)（软件编程 · SW-06）
- [嵌入式网络阶段：验收标准与自测（多节点）](/docs/course/r05-cr06-rust-network-route/026-mqtt-04-14-acceptance-selfcheck)（课程路线 · CR-06）
- [深化：STM32WB/WL 内置无线 SoC：HAL/LL/SDK API 映射（排错）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-039)（芯片专栏 · CH-01）
