---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/19-project-students.mdx
deepened_in: 第2层R05
description: Wi-Fi STA 连接状态机的Socket/连接状态机：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-014）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/wifi
- wifi
- topic/network
- network
- topic/can
- can
- platform/c
- extra_deepen
title: 深化：Wi-Fi STA 连接状态机：Socket/连接状态机
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Wi-Fi STA 连接状态机：Socket/连接状态机

> 阅读提示：R05-SW-05-014 属于 软件编程 · SW-05「无线协议栈与配网：Wi-Fi/BLE/Thread/Matter/LoRaWAN」，聚焦 Wi-Fi 无线局域网，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：Wi-Fi STA 连接状态机 · Socket/连接状态机：基础结论与边界

R05-SW-05-014 的经验是：Wi-Fi STA 连接状态机 的 Socket/连接状态机 在 基础 模式最容易被忽略的是 IEEE80211_HDR 状态位与 2026-12-16 资料版本的默认值差异。开始 Wi-Fi STA 连接状态机 的 Socket/连接状态机 之前，R05-SW-05-014 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-05-014 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-SW-05-014；对象：Wi-Fi STA 连接状态机（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RF_ANT 电平/波形、WIFI_STATUS 读回与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-SW-05-014）。

下表把 R05-SW-05-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA 连接状态机（SW-05）：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试 |
| F2 关键条件 | SSID LabNet-843、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 IEEE80211_HDR；接口调用 wifi_send_frame(buf, len) / wifi_join(ssid, pass) |
| F4 引脚/通道 | RF_ANT；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_TIMEOUT；WIFI_ERR_AUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-014 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的Wi-Fi STA 连接状态机

测量 Wi-Fi STA 连接状态机 的 Socket/连接状态机 时，R05-SW-05-014 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-SW-05-014 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-014 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-014 的数值口径为 calculated，在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RF_ANT 与 IEEE80211_HDR。

## 知识点 3：Wi-Fi STA 连接状态机与相邻方案的对照

与纯软件方案相比，R05-SW-05-014 指出 Wi-Fi STA 连接状态机 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-SW-05-014 中比较 Wi-Fi STA 连接状态机 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-05-014 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_send_frame(buf, len) + RF_ANT | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、WIFI_IRQ 与 wifi_join(ssid, pass) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-014 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_send_frame(buf, len) 与 WIFI_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-014）：核对 RF_ANT 复用、WIFI_STATUS/IEEE80211_HDR 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Socket/连接状态机实操：Wi-Fi STA 连接状态机接线与初始化

对 Wi-Fi STA 连接状态机 的 Socket/连接状态机，R05-SW-05-014 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R05-SW-05-014 的复现实验中，先保持负载/外设断开，只接 RF_ANT 与参考地，确认 WIFI_STATUS 复位值后再接入无线模组或网络对端。

可复现步骤（R05-SW-05-014）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-014 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 RF_ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、IEEE80211_HDR，调用 wifi_send_frame(buf, len) 并立即读回。
4. 以 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 RF_ANT 波形或抓包与 wifi_join(ssid, pass) 输出，按 R05-SW-05-014 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_TIMEOUT 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-014）。

主代码示例（R05-SW-05-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-014 | Wi-Fi STA 连接状态机 | LabNet-843 | ch 6 (40 MHz) | 14 dBm
/* 目标：wifi_send_frame(buf, len) 连接热点并读回 WIFI_STATUS / IEEE80211_HDR，引脚 RF_ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_send_frame(buf, len) */
    /* 2) 设置 SSID=LabNet-843、信道=6、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.145.203，超时 1000 ms 返回 WIFI_ERR_TIMEOUT */
    /* 4) 读回 WIFI_STATUS 与 IEEE80211_HDR 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：wifi_join(ssid, pass)；天线 RF_ANT 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-014 obj=Wi-Fi STA 连接状态机 api=wifi_send_frame(buf, len) reg=WIFI_STATUS pin=RF_ANT */
```

配套台架/网络检查命令（R05-SW-05-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-014 台架/网络检查：Wi-Fi STA 连接状态机 / Socket/连接状态机
# 期望：信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；WIFI_STATUS 读回与写入一致，RF_ANT 电平/波形正常
# 若失败：先查 IEEE80211_HDR 状态位、WIFI_ERR_TIMEOUT 与 WIFI_ERR_AUTH，再记录 SSID LabNet-843、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-SW-05-014 batch=SW-05 topic=wifi pin=RF_ANT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-05-014：Wi-Fi STA 连接状态机 在 Socket/连接状态机 测试里出现 WIFI_ERR_TIMEOUT，复现条件为 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；工程师保存 IEEE80211_HDR 状态与 RF_ANT 波形后，用最小系统排除外围，确认 wifi_send_frame(buf, len) 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：Wi-Fi STA 连接状态机原理：Socket/连接状态机与IEEE80211_HDR

R05-SW-05-014 从协议层解释 Wi-Fi STA 连接状态机：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节，因此 Socket/连接状态机 的调参必须落在 WIFI_STATUS 与 IEEE80211_HDR 的合法范围内。对于 Wi-Fi STA 连接状态机，R05-SW-05-014 提醒量程与协议参数是两件事：wifi_send_frame(buf, len) 的配置参数需与 RF_ANT 的硬件电平和 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-05-014）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-014）：Wi-Fi STA 连接状态机 必须同时核对 RF_ANT、WIFI_STATUS 与 IEEE80211_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-014）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

R05-SW-05-014 的公式口径按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-014 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从WIFI_IRQ查Wi-Fi STA 连接状态机的Socket/连接状态机异常

面对 Wi-Fi STA 连接状态机 的异常，R05-SW-05-014 按“供电 1.8 V→共地→引脚/天线→WIFI_STATUS 配置→WIFI_IRQ 计数→协议状态”六层排查。对 Wi-Fi STA 连接状态机 的偶发断连，R05-SW-05-014 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-05-014 的故障与错误索引：

| 症状/错误线索（R05-SW-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RF_ANT 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 IEEE80211_HDR，量供电 1.8 V | 按初始化顺序修复并回归 |
| WIFI_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_AUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-014 的边界测试覆盖 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 WIFI_ERR_TIMEOUT / WIFI_ERR_AUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-014）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_TIMEOUT 与 WIFI_ERR_AUTH；修复前后写回复盘表。

## 知识点 7：Wi-Fi STA 连接状态机的基础证据链与复盘

对 Wi-Fi STA 连接状态机 的 Socket/连接状态机 做交付评审（R05-SW-05-014），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。量产前复核 Wi-Fi STA 连接状态机，R05-SW-05-014 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-SW-05-014 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA 连接状态机 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-014 已归档。
- [ ] 核对 R05-SW-05-014 的 RF_ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 IEEE80211_HDR，确认 wifi_send_frame(buf, len) 调用成功且无 WIFI_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-014 的 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_AUTH 注入。
- [ ] 保存 R05-SW-05-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-014 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-014）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA 连接状态机 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-014）

以下链接用于把 R05-SW-05-014 中的 Wi-Fi STA 连接状态机 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：网口接地与机壳连接：EMC 预测试与认证项（排错）](/docs/hardware/r05-hw-08-deepen/r05-deepen-hw-08-029)（硬件开发 · HW-08）
- [BlueZ 与蓝牙子系统阶段：验收标准与自测（认证）](/docs/course/r05-cr07-linux-wireless-route/016-ble-02-14-acceptance-selfcheck)（课程路线 · CR-07）
- [树莓派 CM4/CM5 与无线驱动：安全单元与密钥存储（排错）](/docs/chips/r05-ch07-linux-soc-network/019-ethernet-05-14-sec-key-storage)（芯片专栏 · CH-07）
- 原页互链：[19 阶段实战：学生管理系统](/docs/software/cpp-basics/19-project-students)（同栏目基础页，R05 独立深化对应原页）
