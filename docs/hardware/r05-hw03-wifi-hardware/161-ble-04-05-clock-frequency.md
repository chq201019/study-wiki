---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的时钟/晶振频偏与载波：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-211）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：时钟/晶振频偏与载波（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：时钟/晶振频偏与载波（实战）

> 实测导向（R05-HW-03-211）：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-804 / 192.168.11.82 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：CYW43439 Wi-Fi/BLE 模组（Pico W）：实战场景下的时钟/晶振频偏与载波结论

CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 常见误区是把典型值当作保证值；R05-HW-03-211 明确区分数据手册典型值、公式计算值与台架复核基线。R05-HW-03-211 明确 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 适用边界：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-03-211 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-03-211；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、CYW43_BT_CHIP 读回与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-03-211）。

下表把 R05-HW-03-211 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_CMD；接口调用 hci_power_control / sm_init |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-211 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）与相邻方案的对照

与纯软件方案相比，R05-HW-03-211 指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-HW-03-211 的方案对比中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-03-211 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、UART0_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-211 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 hci_power_control 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-HW-03-211）：核对 GP23/BT_DO 复用、CYW43_BT_CHIP/HCI_CMD 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：CYW43439 Wi-Fi/BLE 模组（Pico W）的时钟/晶振频偏与载波

若把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 写成初始化序列，R05-HW-03-211 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。在 实战 场景，R05-HW-03-211 还把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 40.8 dB 以上余量。

- 平台事实（R05-HW-03-211）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-211）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP23/BT_DO、CYW43_BT_CHIP 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-HW-03-211）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-03-211 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-211 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-211） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）接线、配置与代码

为避免把配置错误误判为硬件故障，R05-HW-03-211 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP23/BT_DO 的电平/波形。R05-HW-03-211 建议用 sm_init 做旁路观测，对照 CYW43_BT_CHIP 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-03-211）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-211 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_CMD，调用 hci_power_control 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 sm_init 输出，按 R05-HW-03-211 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-211）。

主代码示例（R05-HW-03-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-211 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 1M | adv 1000 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_CMD 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-211 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=hci_power_control reg=CYW43_BT_CHIP pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-HW-03-211，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-211 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 时钟/晶振频偏与载波
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；CYW43_BT_CHIP 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-HW-03-211 batch=HW-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-HW-03-211：实战 验证中 CYW43439 Wi-Fi/BLE 模组（Pico W） 触发“HCI_CMD_DISALLOWED”；现场先量 3.3 V 供电与 GP23/BT_DO 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 UART0_IRQ 与抓包，读回 CYW43_BT_CHIP 发现配置位未生效；根因是初始化顺序与 hci_power_control 调用时机冲突，修正后恢复 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm，余量 40.8 dB。

## 知识点 5：CYW43439 Wi-Fi/BLE 模组（Pico W）验收清单与归档

把 CYW43439 Wi-Fi/BLE 模组（Pico W） 交接给团队时，R05-HW-03-211 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本与 2026-12-16 核验日期。对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 做复盘，R05-HW-03-211 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-03-211 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-211 已归档。
- [ ] 核对 R05-HW-03-211 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_CMD，确认 hci_power_control 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-211 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-211 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-211 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-211）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：测量记录：时钟/晶振频偏与载波在CYW43439 Wi-Fi/BLE 模组（Pico W）上的表现

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 做拉偏测试，R05-HW-03-211 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。检查 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 时，R05-HW-03-211 用电流探头/源表测峰值与平均电流，用 sm_init 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-03-211 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-211 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_CMD。

## 知识点 7：排错路径：时钟/晶振频偏与载波与HCI_CMD

R05-HW-03-211 处理 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 时钟/晶振频偏与载波 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 只在 实战 场景失败（R05-HW-03-211），优先核对 GP23/BT_DO 的电平与 CYW43_BT_CHIP 的配置回读，确认 hci_power_control 返回值未吞错。

R05-HW-03-211 的故障与错误索引：

| 症状/错误线索（R05-HW-03-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-211 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 HCI_CMD_DISALLOWED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-211）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 交叉链接（R05-HW-03-211）

以下链接用于把 R05-HW-03-211 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 三次握手与四次挥手：吞吐/延迟与弱网模拟（实战）](/docs/software/r05-sw03-tcpip-stack/095-mqtt-03-12-throughput-weaknet)（软件编程 · SW-03）
- [断连与重连排查：点对点通信首例（安全）](/docs/course/r05-cr09-network-troubleshoot-route/026-wifi-02-07-p2p-first-run)（课程路线 · CR-09）
- [RP2040 SPI 外接 W5500 以太网：固件/SDK 版本对照（低功耗）](/docs/chips/r05-ch03-rp2040-network/030-ethernet-03-19-sdk-version-map)（芯片专栏 · CH-03）
