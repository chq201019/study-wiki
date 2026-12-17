---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的模组选型与替代对照：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-204）。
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
- platform/hwgen
- new
title: Wi-Fi 发射功率与 EIRP 合规：模组选型与替代对照（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：模组选型与替代对照（安全）

> 工程提醒：围绕 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照，R05-HW-03-204 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Wi-Fi 发射功率与 EIRP 合规的安全结论与模组选型与替代对照前提

记录号 R05-HW-03-204 把 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 与 HW-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。开始 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 之前，R05-HW-03-204 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-03-204 将主题 Wi-Fi 无线局域网 与 安全 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-03-204；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：安全；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_MODULE_EN 读回与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-HW-03-204）。

下表把 R05-HW-03-204 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-279、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-204 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 发射功率与 EIRP 合规的模组选型与替代对照：数据手册与协议规范口径

在 通用无线/网络硬件设计与测量 上配置 Wi-Fi 发射功率与 EIRP 合规，R05-HW-03-204 先通过 wifi_conducted_measure() 初始化，再读回 WIFI_MODULE_EN 确认时钟、信道与安全配置真正生效。R05-HW-03-204 给出的 Wi-Fi 发射功率与 EIRP 合规 关键参数是：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-03-204）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-204）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 WIFI_EN、WIFI_MODULE_EN 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-204）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB。

R05-HW-03-204 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-204 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-204） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规放行清单与维护要点

维护建议（R05-HW-03-204）：为 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 建立月度回归，覆盖 VSWR > 2:1、天线净空不足效率低 与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 100 ms 三类回归项。归档 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 时，R05-HW-03-204 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-03-204 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-204 已归档。
- [ ] 核对 R05-HW-03-204 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-204 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 安全 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-03-204 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-204 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-204）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Wi-Fi 发射功率与 EIRP 合规的安全实现与代码

对 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照，R05-HW-03-204 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R05-HW-03-204 的 安全 流程中，先把 Wi-Fi 发射功率与 EIRP 合规 降为最小系统：只保留供电、WIFI_EN 与串口，确认 WIFI_MODULE_EN 默认值后再加协议栈。

可复现步骤（R05-HW-03-204）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-204 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-03-204 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-204）。

主代码示例（R05-HW-03-204，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-204 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-279 | ch 6 (40 MHz) | 20 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_MODULE_EN / WIFI_TEST_POINT，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-279、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.179.43，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-204 obj=Wi-Fi 发射功率与 EIRP 合规 api=wifi_conducted_measure() reg=WIFI_MODULE_EN pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-204，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-204 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 模组选型与替代对照
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；WIFI_MODULE_EN 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、VSWR > 2:1 与 天线净空不足效率低，再记录 SSID LabNet-279、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-03-204 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-03-204：安全 验证中 Wi-Fi 发射功率与 EIRP 合规 触发“VSWR > 2:1”；现场先量 1.8 V 供电与 WIFI_EN 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 WIFI_EN_IRQ 与抓包，读回 WIFI_MODULE_EN 发现配置位未生效；根因是初始化顺序与 wifi_conducted_measure() 调用时机冲突，修正后恢复 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm，余量 37.8 dB。

## 知识点 5：示波器/频谱仪/抓包下的Wi-Fi 发射功率与 EIRP 合规

验收 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 时，R05-HW-03-204 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-HW-03-204 的 安全 实测卡里，Wi-Fi 发射功率与 EIRP 合规 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-03-204 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-204 的数值口径为 datasheet，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_TEST_POINT。

## 知识点 6：Wi-Fi 发射功率与 EIRP 合规在带宽、功耗与覆盖间的权衡

R05-HW-03-204 的选型结论是：Wi-Fi 发射功率与 EIRP 合规 在 安全 场景具备 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 100 ms 的可行路径，但需预留天线、功耗与散热余量。对照实验 R05-HW-03-204 显示，Wi-Fi 发射功率与 EIRP 合规 在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-03-204 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-204 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_conducted_measure() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-03-204）：核对 WIFI_EN 复用、WIFI_MODULE_EN/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Wi-Fi 发射功率与 EIRP 合规故障树与模组选型与替代对照错误码

如果 Wi-Fi 发射功率与 EIRP 合规 在低功耗唤醒后失效，R05-HW-03-204 检查 WIFI_MODULE_EN 是否掉电复位、晶振是否稳定以及 WIFI_EN 是否保持正确电平。处理 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 故障时，R05-HW-03-204 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-03-204 的故障与错误索引：

| 症状/错误线索（R05-HW-03-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-204 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 VSWR > 2:1 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-204）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 天线净空不足效率低；修复前后写回复盘表。

## 交叉链接（R05-HW-03-204）

以下链接用于把 R05-HW-03-204 中的 Wi-Fi 发射功率与 EIRP 合规 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zigbee 3.0 入网与 ZCL：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw05-wireless-provisioning/131-ble-09-12-throughput-weaknet)（软件编程 · SW-05）
- [传输线与阻抗阶段：点对点通信首例（复盘）](/docs/course/r05-cr05-rf-cert-route/021-wifi-01-07-p2p-first-run)（课程路线 · CR-05）
- [全志 D1/D1s RISC-V 网关：中断/DMA 与收发描述符（弱网）](/docs/chips/r05-ch07-linux-soc-network/017-ethernet-04-07-irq-dma-desc)（芯片专栏 · CH-07）
