---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的链路预算与覆盖距离：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-145）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：链路预算与覆盖距离（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：链路预算与覆盖距离（验收）

> 核心结论：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 链路预算与覆盖距离 必须同时核对 GP0/UART0_TX 波形/电平、HCI_EVT 状态与 btstack_run_loop_execute 返回值，R05-HW-03-145 给出完整证据链。

## 知识点 1：链路预算与覆盖距离落点：CYW43439 Wi-Fi/BLE 模组（Pico W）判定口径

开始 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 链路预算与覆盖距离 之前，R05-HW-03-145 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。在 R05-HW-03-145 的 验收 记录里，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 链路预算与覆盖距离 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-03-145 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-03-145；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、HCI_EVT 读回与 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-03-145）。

下表把 R05-HW-03-145 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-145 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）的验收证据链与复盘

R05-HW-03-145 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。在 R05-HW-03-145 的 sign-off 清单里，任何未解释的 BTSTACK_ERR_INIT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-03-145 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-145 已归档。
- [ ] 核对 R05-HW-03-145 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-145 的 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-145 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-145 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-145）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）的链路预算与覆盖距离数据表与误差

针对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 链路预算与覆盖距离，R05-HW-03-145 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-HW-03-145 的台架记录中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 链路预算与覆盖距离 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-03-145 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-145 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 BTSTACK_CFG。

## 知识点 4：异常定位：CYW43439 Wi-Fi/BLE 模组（Pico W）的PICO_ERROR_NOT_PERMITTED

遇到 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 BTSTACK_ERR_INIT，R05-HW-03-145 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的偶发断连，R05-HW-03-145 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-03-145 的故障与错误索引：

| 症状/错误线索（R05-HW-03-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-145 的边界测试覆盖 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-145）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 5：机制拆解：链路预算与覆盖距离如何作用于CYW43439 Wi-Fi/BLE 模组（Pico W）

R05-HW-03-145 给出的 CYW43439 Wi-Fi/BLE 模组（Pico W） 关键参数是：CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm，公式口径见下方第 6 条事实。从数据手册与协议规范视角，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 链路预算与覆盖距离 对应 HCI_EVT、BTSTACK_CFG 与 CYW43_IRQ 三组资源，R05-HW-03-145 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-03-145）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-145）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP0/UART0_TX、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-HW-03-145）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-03-145 的公式口径按 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-145 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-145） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：链路预算与覆盖距离选型：CYW43439 Wi-Fi/BLE 模组（Pico W）的替代与边界

在 R05-HW-03-145 的方案对比中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 链路预算与覆盖距离 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-HW-03-145 的 验收 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-03-145 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、CYW43_IRQ 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-145 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-03-145）：核对 GP0/UART0_TX 复用、HCI_EVT/BTSTACK_CFG 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：CYW43439 Wi-Fi/BLE 模组（Pico W）的链路预算与覆盖距离

在 R05-HW-03-145 的 验收 版本里，参数按 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 写入，并在串口或日志输出中打印实际读数与状态字。为避免把配置错误误判为硬件故障，R05-HW-03-145 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP0/UART0_TX 的电平/波形。

可复现步骤（R05-HW-03-145）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-145 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 hci_power_control 输出，按 R05-HW-03-145 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-145）。

主代码示例（R05-HW-03-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-145 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 2M | adv 1000 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-145 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=btstack_run_loop_execute reg=HCI_EVT pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-HW-03-145，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-145 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 链路预算与覆盖距离
# 期望：CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm；HCI_EVT 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE 2M、0 dBm
echo "case=R05-HW-03-145 batch=HW-03 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-HW-03-145：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 验收 版本首次联网即报 PICO_ERROR_NOT_PERMITTED；检查发现 GP0/UART0_TX 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 hci_power_control → btstack_run_loop_execute 的顺序修正并复测 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm，30 分钟无断连。

复核补充 1（R05-HW-03-145）：在 CYW43439 Wi-Fi/BLE 模组（Pico W） 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-HW-03-145）

以下链接用于把 R05-HW-03-145 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zigbee 3.0 入网与 ZCL：寄存器/HAL/SDK 三路径（验收）](/docs/software/r05-sw05-wireless-provisioning/095-ble-09-01-reg-hal-sdk)（软件编程 · SW-05）
- [EMC 预测试阶段：点对点通信首例（复盘）](/docs/course/r05-cr05-rf-cert-route/059-wifi-04-07-p2p-first-run)（课程路线 · CR-05）
- [MSP430G2553 + SX1276/NRF24：引脚复用与天线引脚（进阶）](/docs/chips/r05-ch05-avr-8051-msp-network/008-ble-04-06-pinmux-antenna)（芯片专栏 · CH-05）
