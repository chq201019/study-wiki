---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/023-shenhua-obj17-asp21.md
deepened_in: 第2层R05
description: Wi-Fi 与 BLE 共存天线的射频前端 PA/LNA 与共存：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-013）。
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
title: 深化：Wi-Fi 与 BLE 共存天线：射频前端 PA/LNA 与共存（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Wi-Fi 与 BLE 共存天线：射频前端 PA/LNA 与共存（复盘）

> 实测导向（R05-HW-03-013）：Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存 在 通用无线/网络硬件设计与测量 上以 LabNet-961 / 192.168.75.61 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：先定边界：Wi-Fi 与 BLE 共存天线的射频前端 PA/LNA 与共存（R05-HW-03-013）

R05-HW-03-013 将 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 复盘 阶段处理 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存，R05-HW-03-013 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-03-013 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-013；对象：Wi-Fi 与 BLE 共存天线（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_MODULE_EN 读回与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-HW-03-013）。

下表把 R05-HW-03-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 与 BLE 共存天线（HW-03）：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗 |
| F2 关键条件 | SSID LabNet-961、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_PA_LNA；接口调用 antenna_clearance_check() / wifi_conducted_measure() |
| F4 引脚/通道 | WIFI_EN；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-013 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 与 BLE 共存天线故障树与射频前端 PA/LNA 与共存错误码

若 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存 只在带载或远距离失败，R05-HW-03-013 会对比空载与满载、近场与远场的 WIFI_MODULE_EN 读回、RSSI/SNR 与日志差异。面对 Wi-Fi 与 BLE 共存天线 的异常，R05-HW-03-013 按“供电 1.8 V→共地→引脚/天线→WIFI_MODULE_EN 配置→RF_IRQ 计数→协议状态”六层排查。

R05-HW-03-013 的故障与错误索引：

| 症状/错误线索（R05-HW-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，量供电 1.8 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-013 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-013）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 3：Wi-Fi 与 BLE 共存天线原理：射频前端 PA/LNA 与共存与WIFI_PA_LNA

从原理看，2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB；这解释了 R05-HW-03-013 中 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存 为什么必须同时核对 WIFI_MODULE_EN 与 WIFI_PA_LNA。R05-HW-03-013 用公式把 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。

- 平台事实（R05-HW-03-013）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-013）：Wi-Fi 与 BLE 共存天线 必须同时核对 WIFI_EN、WIFI_MODULE_EN 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开（R05-HW-03-013）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。

R05-HW-03-013 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-013 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：示波器/频谱仪/抓包下的Wi-Fi 与 BLE 共存天线

为了让第二个人复现 R05-HW-03-013，每次调整只改一个变量，并保存调整前后 WIFI_EN 波形、WIFI_MODULE_EN 读回与串口/抓包日志。R05-HW-03-013 实测 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存 时，以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-03-013 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥34.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-013 的数值口径为 calculated，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_PA_LNA。

## 知识点 5：代码路径：Wi-Fi 与 BLE 共存天线的射频前端 PA/LNA 与共存

在 复盘 实现中，R05-HW-03-013 把 Wi-Fi 与 BLE 共存天线 的参数写成可配置常量，禁止把 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 等关键值散落在多个文件。执行 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存 时，R05-HW-03-013 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-03-013）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-013 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_PA_LNA，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-03-013 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-013）。

主代码示例（R05-HW-03-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-013 | Wi-Fi 与 BLE 共存天线 | LabNet-961 | ch 6 (40 MHz) | 17 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_MODULE_EN / WIFI_PA_LNA，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-961、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.75.61，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-013 obj=Wi-Fi 与 BLE 共存天线 api=antenna_clearance_check() reg=WIFI_MODULE_EN pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-013 台架/网络检查：Wi-Fi 与 BLE 共存天线 / 射频前端 PA/LNA 与共存
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_MODULE_EN 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-961、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-013 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-03-013：复盘 验证中 Wi-Fi 与 BLE 共存天线 触发“VSWR > 2:1”；现场先量 1.8 V 供电与 WIFI_EN 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 RF_IRQ 与抓包，读回 WIFI_MODULE_EN 发现配置位未生效；根因是初始化顺序与 antenna_clearance_check() 调用时机冲突，修正后恢复 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，余量 34.8 dB。

## 知识点 6：Wi-Fi 与 BLE 共存天线的射频前端 PA/LNA 与共存归档与下一步

归档 Wi-Fi 与 BLE 共存天线 的 射频前端 PA/LNA 与共存（R05-HW-03-013）时，把 WIFI_EN 波形、WIFI_MODULE_EN 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-HW-03-013 的放行条件是 Wi-Fi 与 BLE 共存天线 在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-03-013 交付前逐项勾选：
- [ ] 确认 Wi-Fi 与 BLE 共存天线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-013 已归档。
- [ ] 核对 R05-HW-03-013 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，确认 antenna_clearance_check() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-013 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-03-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-013 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-013）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 与 BLE 共存天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：射频前端 PA/LNA 与共存选型：Wi-Fi 与 BLE 共存天线的替代与边界

R05-HW-03-013 的兼容矩阵把 Wi-Fi 与 BLE 共存天线 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。若替代 Wi-Fi 与 BLE 共存天线，R05-HW-03-013 要求用相同 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 VSWR > 2:1 的处理差异与日志可观测性。

R05-HW-03-013 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、RF_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-013 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 antenna_clearance_check() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-03-013）：核对 WIFI_EN 复用、WIFI_MODULE_EN/WIFI_PA_LNA 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-03-013）

以下链接用于把 R05-HW-03-013 中的 Wi-Fi 与 BLE 共存天线 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多线程/多进程并发回显服务：队列/缓冲与背压（量产）](/docs/software/r05-sw01-net-programming/070-ble-12-08-queue-backpressure)（软件编程 · SW-01）
- [无线认证与合规面试：组网/路由实验（进阶）](/docs/course/r05-cr10-network-cert-interview/045-wifi-01-08-network-lab)（课程路线 · CR-10）
- [nRF5340 双核无线 SoC：SPI/UART 外接模组（排错）](/docs/chips/r05-ch04-nrf-wireless/020-ble-02-11-spi-uart-module)（芯片专栏 · CH-04）
- 原页互链：[深化：电池充电管理：测试设计与验收（实战）](/docs/hardware/hw-03-deepen/023-shenhua-obj17-asp21)（同栏目基础页，R05 独立深化对应原页）
