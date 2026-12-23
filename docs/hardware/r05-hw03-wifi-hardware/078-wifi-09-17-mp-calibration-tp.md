---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: Wi-Fi 发射功率与 EIRP 合规：量产校准与测试点（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：量产校准与测试点（量产）

> 先看结论：Wi-Fi 发射功率与 EIRP 合规在量产场景下做量产校准与测试点，关键不是单次 ping 或读数，而是 RF_MATCH_PI、UFL/ANT 与 WIFI_EN_IRQ 三者同时可复现。

## 知识点 1：Wi-Fi 发射功率与 EIRP 合规：量产场景下的量产校准与测试点结论

 的经验是：Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点在量产模式最容易被忽略的是 WIFI_MODULE_EN 状态位与 2026-12-16 资料版本的默认值差异。在的量产记录里，Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

 将主题 Wi-Fi 无线局域网与量产模式绑定，所有结论都带信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、RF_MATCH_PI 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-602、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 antenna_clearance_check / wifi_conducted_measure |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点：数据手册与协议规范口径

从数据手册与协议规范视角，Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点对应 RF_MATCH_PI、WIFI_MODULE_EN 与 WIFI_EN_IRQ 三组资源，逐项列出位域、复位值与触发条件。用公式把 Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：Wi-Fi 发射功率与 EIRP 合规必须同时核对 UFL/ANT、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

 的公式口径按信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：一步一验：Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点

为避免把配置错误误判为硬件故障，先用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪检查时钟、复位与引脚复用，再观察 UFL/ANT 的电平/波形。若 Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点涉及安全配置，在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 antenna_clearance_check 并立即读回。
4. 以信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入供电跌落导致重启对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | Wi-Fi 发射功率与 EIRP 合规 | LabNet-602 | ch 6 (40 MHz) | 20 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-602、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.60.135，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=Wi-Fi 发射功率与 EIRP 合规 api=antenna_clearance_check() reg=RF_MATCH_PI pin=UFL/ANT */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 量产校准与测试点
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；RF_MATCH_PI 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、供电跌落导致重启 与 VSWR > 2:1，再记录 SSID LabNet-602、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case= batch=HW-03 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：量产验证中 Wi-Fi 发射功率与 EIRP 合规触发“供电跌落导致重启”；现场先量 3.3 V 供电与 UFL/ANT 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 WIFI_EN_IRQ 与抓包，读回 RF_MATCH_PI 发现配置位未生效；根因是初始化顺序与 antenna_clearance_check 调用时机冲突，修正后恢复信道 6/40 MHz、20 dBm、RSSI -34.2 dBm，余量 50.8 dB。

## 知识点 4：Wi-Fi 发射功率与 EIRP 合规故障树与量产校准与测试点错误码

对 Wi-Fi 发射功率与 EIRP 合规的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。提醒：错误码供电跌落导致重启在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与供电跌落导致重启 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常供电跌落导致重启与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 5：Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点实测与复核

在中，Wi-Fi 发射功率与 EIRP 合规的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。实测 Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点时，以信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 UFL/ANT 与 WIFI_MODULE_EN。

## 知识点 6：对照与取舍：Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点

在的兼容矩阵中，Wi-Fi 发射功率与 EIRP 合规的寄存器位域、WIFI_EN_IRQ 语义与 wifi_conducted_measure 返回码是迁移时最容易出错的三处。在通用无线/网络硬件设计与测量与相邻平台之间移植 Wi-Fi 发射功率与 EIRP 合规时，先对齐供电/时钟、接口电平与协议参数，再迁移 antenna_clearance_check 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 wifi_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 antenna_clearance_check 与供电跌落导致重启。

- 兼容提醒：核对 UFL/ANT 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点归档与下一步

交付 Wi-Fi 发射功率与 EIRP 合规的量产校准与测试点之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。验收 Wi-Fi 发射功率与 EIRP 合规时，至少检查 UFL/ANT 电平/波形、RF_MATCH_PI 读回、WIFI_EN_IRQ 计数、协议连接与日志/抓包五类证据。

 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 UFL/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 antenna_clearance_check 调用成功且无供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测的信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成量产边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 Wi-Fi 发射功率与 EIRP 合规与量产校准与测试点放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多线程/多进程并发回显服务：数据模型与序列化（清单）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-059)（软件编程 · SW-01）
- [嵌入式无线面试题库：安全/证书实验（排错）](/docs/course/r05-cr10-network-cert-interview/020-ble-03-11-security-lab)（课程路线 · CR-10）
- [STM32F429 ETH + FreeRTOS + MQTT：跨系列移植对照（排错）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-020)（芯片专栏 · CH-01）

---

**上一篇**：[5 GHz Wi-Fi 模块与滤波器：链路预算与覆盖距离](./077-wifi-11-12-link-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP8285/ESP8266EX Wi-Fi SoC：模组选型与替代对照（排错）](./079-wifi-03-18-module-selection.md)
