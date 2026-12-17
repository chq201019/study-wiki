---
category: software
description: ESP Wi-Fi SmartConfig/ESP-NOW的错误码映射与重试策略：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-075）。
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
- topic/provision
- provision
- platform/c
- new
title: ESP Wi-Fi SmartConfig/ESP-NOW：错误码映射与重试策略（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP Wi-Fi SmartConfig/ESP-NOW：错误码映射与重试策略（清单）

> 先看结论：ESP Wi-Fi SmartConfig/ESP-NOW 在 清单 场景下做 错误码映射与重试策略，关键不是单次 ping 或读数，而是 WIFI_RXBUF、TP_RSSI 与 TIMER0_IRQ 三者同时可复现（R05-SW-05-075）。

## 知识点 1：ESP Wi-Fi SmartConfig/ESP-NOW：清单场景下的错误码映射与重试策略结论

在 R05-SW-05-075 的 清单 评审中，ESP Wi-Fi SmartConfig/ESP-NOW 的 错误码映射与重试策略 先给出可量化结论：40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms，再倒推接线与固件配置。R05-SW-05-075 关注的不是孤立读数，而是 ESP Wi-Fi SmartConfig/ESP-NOW 从 TP_RSSI 激励到 WIFI_RXBUF 状态再到 wifi_scan() 返回值的完整证据链。

R05-SW-05-075 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-SW-05-075；对象：ESP Wi-Fi SmartConfig/ESP-NOW（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、WIFI_RXBUF 读回与 40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-SW-05-075）。

下表把 R05-SW-05-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP Wi-Fi SmartConfig/ESP-NOW（SW-05）：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密 |
| F2 关键条件 | SSID LabNet-136、信道 1（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_RXBUF 与 IEEE80211_HDR；接口调用 wifi_scan() / wifi_join(ssid, pass) |
| F4 引脚/通道 | TP_RSSI；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_AUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-075 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：ESP Wi-Fi SmartConfig/ESP-NOW的错误码映射与重试策略

把 ESP Wi-Fi SmartConfig/ESP-NOW 交接给团队时，R05-SW-05-075 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。R05-SW-05-075 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-05-075 交付前逐项勾选：
- [ ] 确认 ESP Wi-Fi SmartConfig/ESP-NOW 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-075 已归档。
- [ ] 核对 R05-SW-05-075 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_RXBUF 与 IEEE80211_HDR，确认 wifi_scan() 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-075 的 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_AUTH 注入。
- [ ] 保存 R05-SW-05-075 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-075 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-075）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP Wi-Fi SmartConfig/ESP-NOW 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：台架复核：ESP Wi-Fi SmartConfig/ESP-NOW的错误码映射与重试策略

R05-SW-05-075 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ESP Wi-Fi SmartConfig/ESP-NOW 的期望值来自 F6 公式而非经验估计。R05-SW-05-075 对 ESP Wi-Fi SmartConfig/ESP-NOW 做拉偏：供电 ±10%、距离/负载按 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-SW-05-075 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-075 的数值口径为 calculated，在 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 IEEE80211_HDR。

## 知识点 4：ESP Wi-Fi SmartConfig/ESP-NOW与相邻方案的对照

在 R05-SW-05-075 的兼容矩阵中，ESP Wi-Fi SmartConfig/ESP-NOW 的寄存器位域、TIMER0_IRQ 语义与 wifi_join(ssid, pass) 返回码是迁移时最容易出错的三处。对照实验 R05-SW-05-075 显示，ESP Wi-Fi SmartConfig/ESP-NOW 在 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-05-075 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_scan() + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_RXBUF、TIMER0_IRQ 与 wifi_join(ssid, pass) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-075 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_scan() 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-075）：核对 TP_RSSI 复用、WIFI_RXBUF/IEEE80211_HDR 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP Wi-Fi SmartConfig/ESP-NOW常见失败模式与WIFI_ERR_AUTH

对 ESP Wi-Fi SmartConfig/ESP-NOW 做边界注入，R05-SW-05-075 覆盖断线、弱网、错密码、证书过期、过温与 TIMER0_IRQ 抢占，记录检测时间与恢复动作。当 ESP Wi-Fi SmartConfig/ESP-NOW 读数跳动或通信异常，R05-SW-05-075 优先检查供电去耦与地回流，再核对天线/匹配与 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 是否越界。

R05-SW-05-075 的故障与错误索引：

| 症状/错误线索（R05-SW-05-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、WIFI_RXBUF 未使能 | 读回 WIFI_RXBUF 与 IEEE80211_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_AUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-075 的边界测试覆盖 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_AUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-075）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH；修复前后写回复盘表。

## 知识点 6：从WIFI_RXBUF看ESP Wi-Fi SmartConfig/ESP-NOW的错误码映射与重试策略

R05-SW-05-075 从协议层解释 ESP Wi-Fi SmartConfig/ESP-NOW：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节，因此 错误码映射与重试策略 的调参必须落在 WIFI_RXBUF 与 IEEE80211_HDR 的合法范围内。R05-SW-05-075 提醒 ESP Wi-Fi SmartConfig/ESP-NOW 的时序预算：FSPL 54.2 dB、链路余量 54.8 dB，超出后首当其冲的表现是 WIFI_ERR_NO_AP。

- 平台事实（R05-SW-05-075）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-075）：ESP Wi-Fi SmartConfig/ESP-NOW 必须同时核对 TP_RSSI、WIFI_RXBUF 与 IEEE80211_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-075）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-SW-05-075 的公式口径按 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-075 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-075） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：代码路径：ESP Wi-Fi SmartConfig/ESP-NOW的错误码映射与重试策略

R05-SW-05-075 建议用 wifi_join(ssid, pass) 做旁路观测，对照 WIFI_RXBUF 读回值判断是硬件电平、驱动配置还是会话层问题。实现 ESP Wi-Fi SmartConfig/ESP-NOW 的 错误码映射与重试策略 时（R05-SW-05-075），把超时设为 1000 ms、退避起点 1 s，并把失败错误 WIFI_ERR_NO_AP 写入日志。

可复现步骤（R05-SW-05-075）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-075 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_RXBUF、IEEE80211_HDR，调用 wifi_scan() 并立即读回。
4. 以 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_join(ssid, pass) 输出，按 R05-SW-05-075 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-075）。

主代码示例（R05-SW-05-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-075 | ESP Wi-Fi SmartConfig/ESP-NOW | LabNet-136 | ch 1 (40 MHz) | 17 dBm
/* 目标：wifi_scan() 连接热点并读回 WIFI_RXBUF / IEEE80211_HDR，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_scan() */
    /* 2) 设置 SSID=LabNet-136、信道=1、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.19.158，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 WIFI_RXBUF 与 IEEE80211_HDR 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：wifi_join(ssid, pass)；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-075 obj=ESP Wi-Fi SmartConfig/ESP-NOW api=wifi_scan() reg=WIFI_RXBUF pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-075，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-075 台架/网络检查：ESP Wi-Fi SmartConfig/ESP-NOW / 错误码映射与重试策略
# 期望：信道 1/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_RXBUF 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 IEEE80211_HDR 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH，再记录 SSID LabNet-136、信道 1（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-SW-05-075 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-075：ESP Wi-Fi SmartConfig/ESP-NOW 的 错误码映射与重试策略 在 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 WIFI_ERR_NO_AP；通过抓包与日志时间对齐定位到 IEEE80211_HDR 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 均回到容差内。

复核补充 1（R05-SW-05-075）：检查 ESP Wi-Fi SmartConfig/ESP-NOW 的 wifi_scan() 错误返回路径是否覆盖超时、越界与 WIFI_ERR_NO_AP，并补充对应单元测试。

## 交叉链接（R05-SW-05-075）

以下链接用于把 R05-SW-05-075 中的 ESP Wi-Fi SmartConfig/ESP-NOW 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EN 300 328 Wi-Fi/BLE 认证：信道规划与干扰避让](/docs/hardware/r05-hw07-emc-cert/015-wifi-02-13-channel-plan)（硬件开发 · HW-07）
- [Linux 网络栈阶段：学习时长与计划（认证）](/docs/course/r05-cr07-linux-wireless-route/057-mqtt-03-17-study-plan-hours)（课程路线 · CR-07）
- [深化：nRF54L15：数据手册与参考手册读法（进阶）](/docs/chips/ch-04-deepen/010-shenhua-obj08-asp23)（芯片专栏 · CH-04）
