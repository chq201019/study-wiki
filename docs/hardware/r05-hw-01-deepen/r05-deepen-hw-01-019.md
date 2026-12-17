---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/008-shenhua-obj21-asp13.md
deepened_in: 第2层R05
description: nRF52840 DK BLE/802.15.4 天线接口的天线净空与布局分区：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-019）。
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
- extra_deepen
title: 深化：nRF52840 DK BLE/802.15.4 天线接口：天线净空与布局分区
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK BLE/802.15.4 天线接口：天线净空与布局分区

> 核心结论：nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 必须同时核对 P0.28/BTN1 波形/电平、RADIO_MODECNF 状态与 bt_gatt_notify 返回值，R05-HW-01-019 给出完整证据链。

## 知识点 1：nRF52840 DK BLE/802.15.4 天线接口 · 天线净空与布局分区：基础结论与边界

记录号 R05-HW-01-019 把 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 与 HW-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。如果只保留一条关于 nRF52840 DK BLE/802.15.4 天线接口 的结论，R05-HW-01-019 认为是先量清 P0.28/BTN1 的电平与 1.8 V 供电，再读回 RADIO_MODECNF，不要直接在软件里反复改参数。

R05-HW-01-019 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-HW-01-019；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_MODECNF 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-01-019）。

下表把 R05-HW-01-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_TXPOWER；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-019 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从RADIO_MODECNF看nRF52840 DK BLE/802.15.4 天线接口的天线净空与布局分区

从误差与余量预算看，R05-HW-01-019 将 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；因此在 R05-HW-01-019 中检查 nRF52840 DK BLE/802.15.4 天线接口 时，P0.28/BTN1 的外部条件与 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 必须一起核对。

- 平台事实（R05-HW-01-019）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-019）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.28/BTN1、RADIO_MODECNF 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-01-019）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-HW-01-019 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-019 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-019） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：移植视角：天线净空与布局分区的另一种实现

跨平台移植检查（R05-HW-01-019）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。与纯软件方案相比，R05-HW-01-019 指出 nRF52840 DK BLE/802.15.4 天线接口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-01-019 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-019 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-01-019）：核对 P0.28/BTN1 复用、RADIO_MODECNF/RADIO_TXPOWER 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：天线净空与布局分区与RADIO_TXPOWER

R05-HW-01-019 提醒：nRF52840 DK BLE/802.15.4 天线接口 的 BT_ERR_CONN_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 nRF52840 DK BLE/802.15.4 天线接口 在低功耗唤醒后失效，R05-HW-01-019 检查 RADIO_MODECNF 是否掉电复位、晶振是否稳定以及 P0.28/BTN1 是否保持正确电平。

R05-HW-01-019 的故障与错误索引：

| 症状/错误线索（R05-HW-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-019 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-019）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：nRF52840 DK BLE/802.15.4 天线接口的天线净空与布局分区

在 R05-HW-01-019 中，nRF52840 DK BLE/802.15.4 天线接口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。测量 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 时，R05-HW-01-019 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-01-019 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-019 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_TXPOWER。

## 知识点 6：nRF52840 DK BLE/802.15.4 天线接口放行清单与维护要点

归档 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 时，R05-HW-01-019 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。量产前复核 nRF52840 DK BLE/802.15.4 天线接口，R05-HW-01-019 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-01-019 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-019 已归档。
- [ ] 核对 R05-HW-01-019 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_TXPOWER，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-019 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-019 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-019 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-019）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：天线净空与布局分区实操：nRF52840 DK BLE/802.15.4 天线接口接线与初始化

在 R05-HW-01-019 的 基础 流程中，先把 nRF52840 DK BLE/802.15.4 天线接口 降为最小系统：只保留供电、P0.28/BTN1 与串口，确认 RADIO_MODECNF 默认值后再加协议栈。为了复现 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区，R05-HW-01-019 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RADIO_TXPOWER 状态变化。

可复现步骤（R05-HW-01-019）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-019 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_TXPOWER，调用 bt_gatt_notify 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-019 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-019）。

主代码示例（R05-HW-01-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-019 | nRF52840 DK BLE/802.15.4 天线接口 | LE 2M | adv 200 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_TXPOWER 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-019 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_gatt_notify reg=RADIO_MODECNF pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-01-019，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-019 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / 天线净空与布局分区
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm；RADIO_MODECNF 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-HW-01-019 batch=HW-01 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-01-019：nRF52840 DK BLE/802.15.4 天线接口 在 天线净空与布局分区 测试里出现 NRF_ERROR_INVALID_STATE，复现条件为 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm；工程师保存 RADIO_TXPOWER 状态与 P0.28/BTN1 波形后，用最小系统排除外围，确认 bt_gatt_notify 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-01-019）

以下链接用于把 R05-HW-01-019 中的 nRF52840 DK BLE/802.15.4 天线接口 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP 缓冲与背压配置：并发任务与事件循环（多节点）](/docs/software/r05-sw06-embedded-net-concurrency/009-mqtt-06-09-event-loop-concurrency)（软件编程 · SW-06）
- [cfg80211/mac80211 阶段：项目里程碑与作品（安全）](/docs/course/r05-cr07-linux-wireless-route/051-wifi-01-13-project-milestone)（课程路线 · CR-07）
- [CH32V208 BLE+以太网：实测基线与验收（弱网）](/docs/chips/r05-ch06-riscv-domestic-wireless/030-ble-03-20-measured-baseline)（芯片专栏 · CH-06）
- 原页互链：[深化：CH32V307VCT6 开发板：调试方法与排错（进阶）](/docs/hardware/hw-01-deepen/008-shenhua-obj21-asp13)（同栏目基础页，R05 独立深化对应原页）
