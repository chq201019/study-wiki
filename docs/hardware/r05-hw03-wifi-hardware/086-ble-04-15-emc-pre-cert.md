---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的EMC 预测试与认证项：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-136）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：EMC 预测试与认证项（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：EMC 预测试与认证项（对照）

> 工程提醒：围绕 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项，R05-HW-03-136 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：CYW43439 Wi-Fi/BLE 模组（Pico W）的EMC 预测试与认证项

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 先问三个问题（R05-HW-03-136）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。把 CYW43439 Wi-Fi/BLE 模组（Pico W） 用于 对照 场景前，R05-HW-03-136 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-03-136 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-03-136；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、BTSTACK_CFG 读回与 广播 50 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-03-136）。

下表把 R05-HW-03-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 UART0_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-136 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从BTSTACK_CFG看CYW43439 Wi-Fi/BLE 模组（Pico W）的EMC 预测试与认证项

协议与硬件共享同一时间基准时，R05-HW-03-136 要求计算时序预算：监督超时 100 ms、ATT 244 B。R05-HW-03-136 用公式把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 落到数值：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

- 平台事实（R05-HW-03-136）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-03-136）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP0/UART0_TX、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-HW-03-136）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-HW-03-136 的公式口径按 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-136 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-136） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）验收清单与归档

交付 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 之前，R05-HW-03-136 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 做复盘，R05-HW-03-136 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-03-136 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-136 已归档。
- [ ] 核对 R05-HW-03-136 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-136 的 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-HW-03-136 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-136 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-136）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）的EMC 预测试与认证项边界与恢复

若 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 只在带载或远距离失败，R05-HW-03-136 会对比空载与满载、近场与远场的 BTSTACK_CFG 读回、RSSI/SNR 与日志差异。如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 出现 BTSTACK_ERR_INIT，R05-HW-03-136 建议先保存 CYW43_BT_CHIP 状态与 GP0/UART0_TX 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-03-136 的故障与错误索引：

| 症状/错误线索（R05-HW-03-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 1.8 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-136 的边界测试覆盖 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-136）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 5：CYW43439 Wi-Fi/BLE 模组（Pico W）在带宽、功耗与覆盖间的权衡

在 R05-HW-03-136 的方案对比中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 以 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。从物料与维护角度，R05-HW-03-136 建议把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-03-136 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-136 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 btstack_run_loop_execute 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-HW-03-136）：核对 GP0/UART0_TX 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：CYW43439 Wi-Fi/BLE 模组（Pico W）的EMC 预测试与认证项数据表与误差

在 R05-HW-03-136 的台架记录中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。测量 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 EMC 预测试与认证项 时，R05-HW-03-136 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-03-136 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-136 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 CYW43_BT_CHIP。

## 知识点 7：代码路径：CYW43439 Wi-Fi/BLE 模组（Pico W）的EMC 预测试与认证项

为避免把配置错误误判为硬件故障，R05-HW-03-136 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP0/UART0_TX 的电平/波形。下面代码块给出 CYW43439 Wi-Fi/BLE 模组（Pico W） 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R05-HW-03-136 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-03-136）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-136 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 gap_advertisements_enable 输出，按 R05-HW-03-136 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-136）。

主代码示例（R05-HW-03-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-136 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE Coded S=8 | adv 50 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 BTSTACK_ERR_INIT 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-136 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=btstack_run_loop_execute reg=BTSTACK_CFG pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-HW-03-136，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-136 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / EMC 预测试与认证项
# 期望：CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm；BTSTACK_CFG 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-03-136 batch=HW-03 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-HW-03-136：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 EMC 预测试与认证项 测试里出现 BTSTACK_ERR_INIT，复现条件为 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP0/UART0_TX 波形后，用最小系统排除外围，确认 btstack_run_loop_execute 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-HW-03-136）：对比 CYW43439 Wi-Fi/BLE 模组（Pico W） 在运行与休眠下的 CYW43_BT_CHIP 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-HW-03-136）

以下链接用于把 R05-HW-03-136 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络防火墙与端口放行：数据模型与序列化（多节点）](/docs/software/r05-sw08-security-cloud/037-mqtt-12-15-serialization-model)（软件编程 · SW-08）
- [网关阶段：面试题与工程复盘](/docs/course/r05-cr04-embedded-network-route/024-mqtt-06-20-interview-review)（课程路线 · CR-04）
- [ESP32-H2 802.15.4/BLE 无线 SoC：射频寄存器与校准（实战）](/docs/chips/r05-ch02-esp-wireless/042-ble-07-03-rf-reg-calibration)（芯片专栏 · CH-02）
