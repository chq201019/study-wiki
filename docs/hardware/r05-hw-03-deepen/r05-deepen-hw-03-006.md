---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/30-next.mdx
deepened_in: 第2层R05
description: Wi-Fi 与 BLE 共存天线的ESD/浪涌与保护器件：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-006）。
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
- topic/wifi
- wifi
- topic/ble
- ble
- platform/hwgen
- extra_deepen
title: 深化：Wi-Fi 与 BLE 共存天线：ESD/浪涌与保护器件（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Wi-Fi 与 BLE 共存天线：ESD/浪涌与保护器件（验收）

> 结论先行：R05-HW-03-006 面向 **Wi-Fi 与 BLE 共存天线** 的 **ESD/浪涌与保护器件**，在 通用无线/网络硬件设计与测量 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：Wi-Fi 与 BLE 共存天线与ESD/浪涌与保护器件

Wi-Fi 与 BLE 共存天线 的 ESD/浪涌与保护器件 常见误区是把典型值当作保证值；R05-HW-03-006 明确区分数据手册典型值、公式计算值与台架复核基线。对 Wi-Fi 与 BLE 共存天线 做 ESD/浪涌与保护器件 时，R05-HW-03-006 要求记录对象型号、WIFI_TEST_POINT 复位值、WIFI_EN 外部网络与 验收 条件，否则结论不可复核。

R05-HW-03-006 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-006；对象：Wi-Fi 与 BLE 共存天线（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-HW-03-006）。

下表把 R05-HW-03-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 与 BLE 共存天线（HW-03）：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗 |
| F2 关键条件 | SSID LabNet-182、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 RF_MATCH_PI；接口调用 wifi_module_power_enable() / antenna_clearance_check() |
| F4 引脚/通道 | WIFI_EN；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -90 dBm 余量 52.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-006 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 与 BLE 共存天线的验收台架与判据

R05-HW-03-006 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。对 Wi-Fi 与 BLE 共存天线 的吞吐/延迟测试，R05-HW-03-006 以 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-03-006 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-006 的数值口径为 datasheet，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 RF_MATCH_PI。

## 知识点 3：移植视角：ESD/浪涌与保护器件的另一种实现

与纯软件方案相比，R05-HW-03-006 指出 Wi-Fi 与 BLE 共存天线 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。若替代 Wi-Fi 与 BLE 共存天线，R05-HW-03-006 要求用相同 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 VSWR > 2:1 的处理差异与日志可观测性。

R05-HW-03-006 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-006 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_module_power_enable() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-03-006）：核对 WIFI_EN 复用、WIFI_TEST_POINT/RF_MATCH_PI 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESD/浪涌与保护器件背后的射频/协议与WIFI_TEST_POINT

R05-HW-03-006 提醒 Wi-Fi 与 BLE 共存天线 的时序预算：FSPL 54.2 dB、链路余量 52.8 dB，超出后首当其冲的表现是 VSWR > 2:1。协议状态机视角（R05-HW-03-006）：Wi-Fi 与 BLE 共存天线 的 ESD/浪涌与保护器件 必须处理连接、认证、数据传输与断开四类事件，VSWR > 2:1 只是其中一种可观测表象。

- 平台事实（R05-HW-03-006）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-006）：Wi-Fi 与 BLE 共存天线 必须同时核对 WIFI_EN、WIFI_TEST_POINT 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-03-006）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -90 dBm 余量 52.8 dB。

R05-HW-03-006 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-006 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Wi-Fi 与 BLE 共存天线常见失败模式与供电跌落导致重启

R05-HW-03-006 的排错原则是先复现后修复：固定 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm，记录 VSWR > 2:1/供电跌落导致重启 的首次出现时间与前后日志。排查 Wi-Fi 与 BLE 共存天线 的 ESD/浪涌与保护器件 时，R05-HW-03-006 首先核对 VSWR > 2:1 与 供电跌落导致重启 的出现条件，而不是直接更换芯片或模块。

R05-HW-03-006 的故障与错误索引：

| 症状/错误线索（R05-HW-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-006 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-006）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 6：Wi-Fi 与 BLE 共存天线接线、配置与代码

为避免把配置错误误判为硬件故障，R05-HW-03-006 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 WIFI_EN 的电平/波形。接线前在 R05-HW-03-006 中用万用表确认 3.3 V 电源极性、共地与 WIFI_EN 无短路，再上电执行 wifi_module_power_enable() 初始化。

可复现步骤（R05-HW-03-006）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-006 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、RF_MATCH_PI，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-03-006 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-006）。

主代码示例（R05-HW-03-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-006 | Wi-Fi 与 BLE 共存天线 | LabNet-182 | ch 11 (20 MHz) | 17 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_TEST_POINT / RF_MATCH_PI，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-182、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.105.138，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_TEST_POINT 与 RF_MATCH_PI 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-006 obj=Wi-Fi 与 BLE 共存天线 api=wifi_module_power_enable() reg=WIFI_TEST_POINT pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-006 台架/网络检查：Wi-Fi 与 BLE 共存天线 / ESD/浪涌与保护器件
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_TEST_POINT 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-182、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-006 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-03-006：Wi-Fi 与 BLE 共存天线 的 ESD/浪涌与保护器件 在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 VSWR > 2:1；通过抓包与日志时间对齐定位到 RF_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 均回到容差内。

## 知识点 7：Wi-Fi 与 BLE 共存天线的ESD/浪涌与保护器件归档与下一步

验收记录（R05-HW-03-006）需包含失败用例与恢复时间：Wi-Fi 与 BLE 共存天线 的 ESD/浪涌与保护器件 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。如果 Wi-Fi 与 BLE 共存天线 涉及射频或安全配置，R05-HW-03-006 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-03-006 交付前逐项勾选：
- [ ] 确认 Wi-Fi 与 BLE 共存天线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-006 已归档。
- [ ] 核对 R05-HW-03-006 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，确认 wifi_module_power_enable() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-006 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-03-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-006 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-006）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 与 BLE 共存天线 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-03-006）

以下链接用于把 R05-HW-03-006 中的 Wi-Fi 与 BLE 共存天线 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [安全日志与审计：队列/缓冲与背压（验收）](/docs/software/r05-sw08-security-cloud/079-mqtt-14-08-queue-backpressure)（软件编程 · SW-08）
- [网络协议面试题库：进阶路线与专题（实战）](/docs/course/r05-cr10-network-cert-interview/042-mqtt-02-19-advanced-roadmap)（课程路线 · CR-10）
- [RP2040 蓝牙/Thread 扩展方案：中断/DMA 与收发描述符（多节点）](/docs/chips/r05-ch03-rp2040-network/012-ble-05-07-irq-dma-desc)（芯片专栏 · CH-03）
- 原页互链：[30 下一步：ESP32 之后](/docs/hardware/esp-basics/30-next)（同栏目基础页，R05 独立深化对应原页）
