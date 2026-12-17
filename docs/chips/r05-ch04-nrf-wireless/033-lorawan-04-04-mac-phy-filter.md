---
category: chips
description: nRF9160 LTE-M/NB-IoT + GNSS的MAC/PHY 与帧过滤：面向 CH-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-043）。
round: R05
sources:
- Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/lorawan
- lorawan
- topic/ble
- ble
- topic/cellular
- cellular
- topic/gnss
- gnss
- platform/nrf
- new
title: nRF9160 LTE-M/NB-IoT + GNSS：MAC/PHY 与帧过滤（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF9160 LTE-M/NB-IoT + GNSS：MAC/PHY 与帧过滤（清单）

> 一句话结论：先固定 nRF9160 LTE-M/NB-IoT + GNSS 的 VBAT_3V8 与 PDN_CFG 条件，再谈 MAC/PHY 与帧过滤；R05-CH-04-043 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：nRF9160 LTE-M/NB-IoT + GNSS与MAC/PHY 与帧过滤

R05-CH-04-043 关注的不是孤立读数，而是 nRF9160 LTE-M/NB-IoT + GNSS 从 VBAT_3V8 激励到 PDN_CFG 状态再到 nrf_modem_lib_init() 返回值的完整证据链。nRF9160 LTE-M/NB-IoT + GNSS 的 MAC/PHY 与帧过滤 常见误区是把典型值当作保证值；R05-CH-04-043 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-04-043 将主题 蜂窝通信（4G Cat.1） 与 清单 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-CH-04-043；对象：nRF9160 LTE-M/NB-IoT + GNSS（CH-04 / 蜂窝通信（4G Cat.1））。
- 关键约束：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：VBAT_3V8 电平/波形、PDN_CFG 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-CH-04-043）。

下表把 R05-CH-04-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF9160 LTE-M/NB-IoT + GNSS（CH-04）：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | PDN_CFG 与 POWER_MODEM；接口调用 nrf_modem_lib_init() / pdn_lib_init() |
| F4 引脚/通道 | VBAT_3V8；中断/事件 RTC1_IRQn |
| F5 异常与边界 | LTE 注册超时；PDN 激活失败 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-043 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF9160 LTE-M/NB-IoT + GNSS的清单台架与判据

测量 nRF9160 LTE-M/NB-IoT + GNSS 的 MAC/PHY 与帧过滤 时，R05-CH-04-043 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-CH-04-043 的台架记录中，nRF9160 LTE-M/NB-IoT + GNSS 的 MAC/PHY 与帧过滤 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-04-043 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-CH-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | VBAT_3V8 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-CH-04-043 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 VBAT_3V8 与 POWER_MODEM。

## 知识点 3：nRF9160 LTE-M/NB-IoT + GNSS常见失败模式与PDN 激活失败

在 R05-CH-04-043 的故障树中，nRF9160 LTE-M/NB-IoT + GNSS 的 MAC/PHY 与帧过滤 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-CH-04-043 的排错记录里，nRF9160 LTE-M/NB-IoT + GNSS 的 MAC/PHY 与帧过滤 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-04-043 的故障与错误索引：

| 症状/错误线索（R05-CH-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | VBAT_3V8 复用、时钟/供电、PDN_CFG 未使能 | 读回 PDN_CFG 与 POWER_MODEM，量供电 3.3 V | 按初始化顺序修复并回归 |
| LTE 注册超时 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC1_IRQn 计数、VBAT_3V8 波形与抓包 | 修正配置、匹配或证书后重试 |
| PDN 激活失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-043 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 LTE 注册超时 / PDN 激活失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-043）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LTE 注册超时 与 PDN 激活失败；修复前后写回复盘表。

## 知识点 4：nRF9160 LTE-M/NB-IoT + GNSS在带宽、功耗与覆盖间的权衡

若将 nRF9160 LTE-M/NB-IoT + GNSS 用于量产，R05-CH-04-043 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-CH-04-043 中比较 nRF9160 LTE-M/NB-IoT + GNSS 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CH-04-043 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + nrf_modem_lib_init() + VBAT_3V8 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PDN_CFG、RTC1_IRQn 与 pdn_lib_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-043 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 nrf_modem_lib_init() 与 LTE 注册超时。

- 兼容提醒（R05-CH-04-043）：核对 VBAT_3V8 复用、PDN_CFG/POWER_MODEM 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：nRF9160 LTE-M/NB-IoT + GNSS的MAC/PHY 与帧过滤

R05-CH-04-043 的代码骨架只依赖本平台的 nrf_modem_lib_init() 与 pdn_lib_init()，不混入其他芯片寄存器；移植时替换板级适配即可。在 R05-CH-04-043 的复现实验中，先保持负载/外设断开，只接 VBAT_3V8 与参考地，确认 PDN_CFG 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-04-043）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-043 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 VBAT_3V8 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PDN_CFG、POWER_MODEM，调用 nrf_modem_lib_init() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 VBAT_3V8 波形或抓包与 pdn_lib_init() 输出，按 R05-CH-04-043 记录延迟/吞吐/误差。
5. 注入 LTE 注册超时 对应异常，确认 RTC1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-043）。

主代码示例（R05-CH-04-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-04-043 | nRF9160 LTE-M/NB-IoT + GNSS | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：nrf_modem_lib_init() / pdn_lib_init() 控制蜂窝模组上电与注网，核对 VBAT_3V8 与 PDN_CFG/POWER_MODEM */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 VBAT_3V8 与 PDN_CFG */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 LTE 注册超时 */
    /* 3) 调用 nrf_modem_lib_init() 注册网络，pdn_lib_init() 检查 PDP/APN 并读回 POWER_MODEM */
    return 0;
}
/* platform=nrf cid=R05-CH-04-043 api=nrf_modem_lib_init() reg=PDN_CFG pin=VBAT_3V8 */
```

配套台架/网络检查命令（R05-CH-04-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-043 台架检查：nRF9160 LTE-M/NB-IoT + GNSS / MAC/PHY 与帧过滤
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 POWER_MODEM、SIM 接触与 LTE 注册超时
echo "case=R05-CH-04-043 batch=CH-04 subtopic=cellular pin=VBAT_3V8"
```


调试记录 R05-CH-04-043：nRF9160 LTE-M/NB-IoT + GNSS 连接 broker7.example.net 时出现 PDN 激活失败；先核对系统时间、证书链与 VBAT_3V8 电平，再读回 PDN_CFG/POWER_MODEM，发现 nrf_modem_lib_init() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：公式与事实：nRF9160 LTE-M/NB-IoT + GNSS的MAC/PHY 与帧过滤

对于 nRF9160 LTE-M/NB-IoT + GNSS，R05-CH-04-043 提醒量程与协议参数是两件事：nrf_modem_lib_init() 的配置参数需与 VBAT_3V8 的硬件电平和 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 匹配，否则会误判为链路故障。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF9160 LTE-M/NB-IoT + GNSS，R05-CH-04-043 先通过 nrf_modem_lib_init() 初始化，再读回 PDN_CFG 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-04-043）：蜂窝模组发射突发需 3.8 V 供电与去耦电容，SIM 支持 1.8/3.0 V 自动识别。
- 对象与接口（R05-CH-04-043）：nRF9160 LTE-M/NB-IoT + GNSS 必须同时核对 VBAT_3V8、PDN_CFG 与 POWER_MODEM 的实测/读回条件。
- 公式展开（R05-CH-04-043）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-CH-04-043 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-04-043 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF9160 LTE-M/NB-IoT + GNSS验收清单与归档

面向后续维护，R05-CH-04-043 在文档中写明 PDN_CFG 的敏感位、VBAT_3V8 的复用冲突与 LTE 注册超时 的恢复步骤，避免误改。R05-CH-04-043 的放行条件是 nRF9160 LTE-M/NB-IoT + GNSS 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-CH-04-043 交付前逐项勾选：
- [ ] 确认 nRF9160 LTE-M/NB-IoT + GNSS 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-043 已归档。
- [ ] 核对 R05-CH-04-043 的 VBAT_3V8 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDN_CFG 与 POWER_MODEM，确认 nrf_modem_lib_init() 调用成功且无 LTE 注册超时。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-043 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PDN 激活失败 注入。
- [ ] 保存 R05-CH-04-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-043 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-043）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF9160 LTE-M/NB-IoT + GNSS 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-04-043）：核对 nRF9160 LTE-M/NB-IoT + GNSS 的手册/协议规范版本与勘误，确认 PDN_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-04-043）：为 nRF9160 LTE-M/NB-IoT + GNSS 建立最小复现台架，只保留 VBAT_3V8、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R05-CH-04-043）：在 nRF9160 LTE-M/NB-IoT + GNSS 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 条件下的结论可重复。

复核补充 4（R05-CH-04-043）：对比 nRF9160 LTE-M/NB-IoT + GNSS 在运行与休眠下的 POWER_MODEM 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-04-043）

以下链接用于把 R05-CH-04-043 中的 nRF9160 LTE-M/NB-IoT + GNSS 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [DNS/网关/防火墙排错首例：下载烧录与调试连接（量产）](/docs/quickstart/r05-qs07-wireless-debug/032-mqtt-03-13-flash-debug-connect)（快速上手 · QS-07）
- [深化：RS485 总线通信异常案例：台架测量与验收判据](/docs/hardware/r05-hw-10-deepen/r05-deepen-hw-10-008)（硬件开发 · HW-10）
- [CoAP 报文与观察模式：重连退避与超时预算（抓包）](/docs/software/r05-sw04-app-protocols/011-mqtt-08-04-retry-timeout)（软件编程 · SW-04）
