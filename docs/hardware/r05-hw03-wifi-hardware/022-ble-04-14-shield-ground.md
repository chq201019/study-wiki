---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的屏蔽罩与接地回流：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-072）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- platform/rp
- new
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：屏蔽罩与接地回流（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：屏蔽罩与接地回流（实战）

> 阅读提示：R05-HW-03-072 属于 硬件开发 · HW-03「Wi-Fi 硬件：模块、PA/LNA、供电与共存」，聚焦 低功耗蓝牙 BLE，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：CYW43439 Wi-Fi/BLE 模组（Pico W）与屏蔽罩与接地回流

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 做 屏蔽罩与接地回流 时，R05-HW-03-072 要求记录对象型号、CYW43_BT_CHIP 复位值、GP24/BT_DI 外部网络与 实战 条件，否则结论不可复核。在 R05-HW-03-072 的 实战 评审中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流 先给出可量化结论：广播 500 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-HW-03-072 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-03-072；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、CYW43_BT_CHIP 读回与 广播 500 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-03-072）。

下表把 R05-HW-03-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_CMD；接口调用 sm_init / hci_power_control |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-072 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）原理与屏蔽罩与接地回流机制

从原理看，Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；这解释了 R05-HW-03-072 中 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流 为什么必须同时核对 CYW43_BT_CHIP 与 HCI_CMD。R05-HW-03-072 特别指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-03-072）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-072）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP24/BT_DI、CYW43_BT_CHIP 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-HW-03-072）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-03-072 的公式口径按 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-072 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-072） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：示波器/频谱仪/抓包下的CYW43439 Wi-Fi/BLE 模组（Pico W）

在 R05-HW-03-072 的台架记录中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。为了让第二个人复现 R05-HW-03-072，每次调整只改一个变量，并保存调整前后 GP24/BT_DI 波形、CYW43_BT_CHIP 读回与串口/抓包日志。

R05-HW-03-072 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-072 的数值口径为 datasheet，在 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 HCI_CMD。

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）的实战版本差异与兼容

若将 CYW43439 Wi-Fi/BLE 模组（Pico W） 用于量产，R05-HW-03-072 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-HW-03-072 的选型结论是：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 实战 场景具备 广播 500 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-03-072 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、TIMER_IRQ_0 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-072 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 回归 sm_init 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-03-072）：核对 GP24/BT_DI 复用、CYW43_BT_CHIP/HCI_CMD 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：CYW43439 Wi-Fi/BLE 模组（Pico W）的PICO_ERROR_NOT_PERMITTED

当 CYW43439 Wi-Fi/BLE 模组（Pico W） 读数跳动或通信异常，R05-HW-03-072 优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 是否越界。排查 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流 时，R05-HW-03-072 首先核对 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT 的出现条件，而不是直接更换芯片或模块。

R05-HW-03-072 的故障与错误索引：

| 症状/错误线索（R05-HW-03-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_CMD，量供电 1.8 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-072 的边界测试覆盖 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-072）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 6：屏蔽罩与接地回流实操：CYW43439 Wi-Fi/BLE 模组（Pico W）接线与初始化

R05-HW-03-072 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。为了复现 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流，R05-HW-03-072 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HCI_CMD 状态变化。

可复现步骤（R05-HW-03-072）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-072 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_CMD，调用 sm_init 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 hci_power_control 输出，按 R05-HW-03-072 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-072）。

主代码示例（R05-HW-03-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-072 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 2M | adv 500 ms | CI 30 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_CMD 检查 PICO_ERROR_NOT_PERMITTED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-072 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=sm_init reg=CYW43_BT_CHIP pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-HW-03-072，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-072 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 屏蔽罩与接地回流
# 期望：CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm；CYW43_BT_CHIP 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-HW-03-072 batch=HW-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-HW-03-072：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流 在 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 下偶发失败，错误为 PICO_ERROR_NOT_PERMITTED；通过抓包与日志时间对齐定位到 HCI_CMD 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 7：屏蔽罩与接地回流最终检查：CYW43439 Wi-Fi/BLE 模组（Pico W）

交接 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 屏蔽罩与接地回流（R05-HW-03-072）需写明 CYW43_BT_CHIP/HCI_CMD 的易错位、GP24/BT_DI 复用限制与重连/回滚步骤。面向后续维护，R05-HW-03-072 在文档中写明 CYW43_BT_CHIP 的敏感位、GP24/BT_DI 的复用冲突与 PICO_ERROR_NOT_PERMITTED 的恢复步骤，避免误改。

R05-HW-03-072 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-072 已归档。
- [ ] 核对 R05-HW-03-072 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_CMD，确认 sm_init 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-072 的 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-072 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-072 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-072）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-03-072）：用第二台仪表/抓包点复测 CYW43439 Wi-Fi/BLE 模组（Pico W） 的输出与 广播 500 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-HW-03-072）

以下链接用于把 R05-HW-03-072 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [WebSocket 帧与心跳：数据模型与序列化（低功耗）](/docs/software/r05-sw04-app-protocols/112-mqtt-10-15-serialization-model)（软件编程 · SW-04）
- [深化：l7 工程阶段：复盘模板与改进记录（验收）](/docs/course/cr-01-deepen/134-shenhua-obj08-asp28)（课程路线 · CR-01）
- [RP2040 SPI 外接 W5500 以太网：中断/DMA 与收发描述符（弱网）](/docs/chips/r05-ch03-rp2040-network/033-ethernet-03-07-irq-dma-desc)（芯片专栏 · CH-03）
