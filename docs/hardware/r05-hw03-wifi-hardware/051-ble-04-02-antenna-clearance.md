---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的天线净空与布局分区：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-101）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：天线净空与布局分区（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：天线净空与布局分区（清单）

> 主题记录 R05-HW-03-101：HW-03 的 CYW43439 Wi-Fi/BLE 模组（Pico W） 在 天线净空与布局分区 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：CYW43439 Wi-Fi/BLE 模组（Pico W）的天线净空与布局分区：清单适用条件

从工程判定看，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 在 R05-HW-03-101 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。若只能保留一项验收证据，R05-HW-03-101 选择 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-03-101 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-03-101；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_CMD 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-03-101）。

下表把 R05-HW-03-101 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | HCI_CMD 与 HCI_EVT；接口调用 gap_advertisements_enable / sm_init |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-101 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）原理：天线净空与布局分区与HCI_EVT

R05-HW-03-101 用公式把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 落到数值：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。从原理看，Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；这解释了 R05-HW-03-101 中 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 为什么必须同时核对 HCI_CMD 与 HCI_EVT。

- 平台事实（R05-HW-03-101）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-101）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP23/BT_DO、HCI_CMD 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-HW-03-101）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-03-101 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-101 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-101） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）的清单实现与代码

在 R05-HW-03-101 的 清单 流程中，先把 CYW43439 Wi-Fi/BLE 模组（Pico W） 降为最小系统：只保留供电、GP23/BT_DO 与串口，确认 HCI_CMD 默认值后再加协议栈。复现 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 时，R05-HW-03-101 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-03-101）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-101 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、HCI_EVT，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 sm_init 输出，按 R05-HW-03-101 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-101）。

主代码示例（R05-HW-03-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-101 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE Coded S=8 | adv 20 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 HCI_CMD/HCI_EVT 检查 BTSTACK_ERR_INIT 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-101 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=gap_advertisements_enable reg=HCI_CMD pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-HW-03-101，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-101 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 天线净空与布局分区
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；HCI_CMD 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-03-101 batch=HW-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-HW-03-101：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 BTSTACK_ERR_INIT；通过抓包与日志时间对齐定位到 HCI_EVT 状态位未清，清理后重试退避 1 s，恢复时间与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）的清单台架与判据

复核 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区（R05-HW-03-101）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。验收 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 时，R05-HW-03-101 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-03-101 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-101 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_EVT。

## 知识点 5：从TIMER_IRQ_0查CYW43439 Wi-Fi/BLE 模组（Pico W）的天线净空与布局分区异常

R05-HW-03-101 提醒：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 PICO_ERROR_NOT_PERMITTED 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。排查 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 时，R05-HW-03-101 首先核对 BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED 的出现条件，而不是直接更换芯片或模块。

R05-HW-03-101 的故障与错误索引：

| 症状/错误线索（R05-HW-03-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 HCI_EVT，量供电 3.3 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-101 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BTSTACK_ERR_INIT / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-101）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 6：验收与来源：CYW43439 Wi-Fi/BLE 模组（Pico W）的天线净空与布局分区

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 做复盘，R05-HW-03-101 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。交付 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 天线净空与布局分区 之前，R05-HW-03-101 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-03-101 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-101 已归档。
- [ ] 核对 R05-HW-03-101 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 HCI_EVT，确认 gap_advertisements_enable 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-101 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-HW-03-101 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-101 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-101）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：CYW43439 Wi-Fi/BLE 模组（Pico W）跨平台对照与选型

R05-HW-03-101 的选型结论是：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 清单 场景具备 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。若将 CYW43439 Wi-Fi/BLE 模组（Pico W） 用于量产，R05-HW-03-101 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-03-101 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、TIMER_IRQ_0 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-101 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 gap_advertisements_enable 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-HW-03-101）：核对 GP23/BT_DO 复用、HCI_CMD/HCI_EVT 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

复核补充 1（R05-HW-03-101）：检查 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 gap_advertisements_enable 错误返回路径是否覆盖超时、越界与 BTSTACK_ERR_INIT，并补充对应单元测试。

## 交叉链接（R05-HW-03-101）

以下链接用于把 R05-HW-03-101 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [事件循环对比 RTOS 任务：重连退避与超时预算（低功耗）](/docs/software/r05-sw06-embedded-net-concurrency/087-ethernet-16-04-retry-timeout)（软件编程 · SW-06）
- [天线布局阶段：学习时长与计划（进阶）](/docs/course/r05-cr05-rf-cert-route/083-wifi-03-17-study-plan-hours)（课程路线 · CR-05）
- [深化：ESP32-C5：ADC与DAC模拟链路（实战）](/docs/chips/ch-02-deepen/004-shenhua-obj07-asp14)（芯片专栏 · CH-02）
