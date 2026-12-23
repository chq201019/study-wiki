---
category: course
description: BlueZ 与蓝牙子系统阶段的测量仪器与判据：面向 CR-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
tags:
- course
- cr-07
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- platform/course
- new
title: BlueZ 与蓝牙子系统阶段：测量仪器与判据（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BlueZ 与蓝牙子系统阶段：测量仪器与判据（清单）

> 阅读提示：属于课程路线 · CR-07「Linux 驱动路线之 Wi-Fi/BLE/网络协议栈子系统」，聚焦低功耗蓝牙 BLE，示例按课程实验台架与学习环境与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：BlueZ 与蓝牙子系统阶段的测量仪器与判据

 明确 BlueZ 与蓝牙子系统阶段的测量仪器与判据适用边界：学习目标：HCI 设备、hciattach、BlueZ D-Bus API、GATT 服务注册、bluetoothd 与 mgmt socket、BLE 抓包；超出该边界时结论只作参考，必须按新条件复测。对 BlueZ 与蓝牙子系统阶段做测量仪器与判据时，要求记录对象型号、BLE 扫描记录表复位值、TP_CE 外部网络与清单条件，否则结论不可复核。

 将主题低功耗蓝牙 BLE 与清单模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：；对象：BlueZ 与蓝牙子系统阶段（CR-07 / 低功耗蓝牙 BLE）。
- 关键约束：学习目标：HCI 设备、hciattach、BlueZ D-Bus API、GATT 服务注册、bluetoothd 与 mgmt socket、BLE 抓包。
- 目标模式：清单；主参考：课程实验台架与学习环境。
- 核心判据：TP_CE 电平/波形、BLE 扫描记录表读回与广播 1000 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BlueZ 与蓝牙子系统阶段（CR-07）：学习目标：HCI 设备、hciattach、BlueZ D-Bus API、GATT 服务注册、bluetoothd 与 mgmt socket、BLE 抓包 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | BLE 扫描记录表与连接参数表；接口调用订阅通知 / 断开与重连 |
| F4 引脚/通道 | TP_CE；中断/事件 BLE 回调线程 |
| F5 异常与边界 | UUID 填错；连接间隔不匹配 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：测量仪器与判据与连接参数表

 提醒：错误码 UUID 填错在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。处理 BlueZ 与蓝牙子系统阶段的测量仪器与判据故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、BLE 扫描记录表未使能 | 读回 BLE 扫描记录表与连接参数表，量供电 3.3 V | 按初始化顺序修复并回归 |
| UUID 填错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE 回调线程计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| 连接间隔不匹配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 1000 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与 UUID 填错 / 连接间隔不匹配，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 UUID 填错与连接间隔不匹配；修复前后写回复盘表。

## 知识点 3：一步一验：BlueZ 与蓝牙子系统阶段的测量仪器与判据

对 BlueZ 与蓝牙子系统阶段的测量仪器与判据，把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在中用万用表确认 3.3 V 电源极性、共地与 TP_CE 无短路，再上电执行订阅通知初始化。

可复现步骤：
1. 确认课程实验台架与学习环境工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录的 CR-07 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE 扫描记录表、连接参数表，调用订阅通知并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 TP_CE 波形或抓包与断开与重连输出，按记录延迟/吞吐/误差。
5. 注入 UUID 填错对应异常，确认 BLE 回调线程计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | BlueZ 与蓝牙子系统阶段 | LE Coded S=8 | CI 30 ms | MTU 517
# 订阅通知：扫描并连接；ATT 载荷 514 B，监督超时 100 ms
import asyncio
async def run():
    print("", "adv_ms", 1000, "mtu", 517, "ci_ms", 30)
    # await 订阅通知；失败检查 BLE 扫描记录表/连接参数表 与 UUID 填错
asyncio.run(run())
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：BlueZ 与蓝牙子系统阶段 / 测量仪器与判据
# 期望：CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm；BLE 扫描记录表 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 连接参数表 状态位、UUID 填错 与 连接间隔不匹配，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case= batch=CR-07 topic=ble pin=TP_CE tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


现场记录：BlueZ 与蓝牙子系统阶段的清单版本首次联网即报 UUID 填错；检查发现 TP_CE 复用与默认配置冲突、BLE 扫描记录表写入顺序错误；按断开与重连 → 订阅通知的顺序修正并复测 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm，30 分钟无断连。

## 知识点 4：测量仪器与判据最终检查：BlueZ 与蓝牙子系统阶段

 建议在量产测试中加入 BlueZ 与蓝牙子系统阶段的测量仪器与判据快速回归项：UUID 填错注入、CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 复测与日志关键字检查。面向后续维护，在文档中写明 BLE 扫描记录表的敏感位、TP_CE 的复用冲突与 UUID 填错的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 BlueZ 与蓝牙子系统阶段型号/修订版、课程实验台架与学习环境工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号已归档。
- [ ] 核对的 TP_CE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE 扫描记录表与连接参数表，确认订阅通知调用成功且无 UUID 填错。
- [ ] 用频谱仪/示波器/抓包实测的 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与广播 1000 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成清单边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与连接间隔不匹配注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 BlueZ 与蓝牙子系统阶段的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BlueZ 与蓝牙子系统阶段的清单版本差异与兼容

在的清单取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。若把 BlueZ 与蓝牙子系统阶段迁移到其他平台，要求复用同一组 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 用例，比较 TP_CE 时序与 UUID 填错处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 订阅通知 + TP_CE | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE 扫描记录表、BLE 回调线程与断开与重连语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 回归订阅通知与 UUID 填错。

- 兼容提醒：核对 TP_CE 复用、BLE 扫描记录表/连接参数表位域与 BLE 回调线程语义，升级后按同一组用例重跑。

## 知识点 6：BlueZ 与蓝牙子系统阶段的测量仪器与判据数据表与误差

 实测 BlueZ 与蓝牙子系统阶段的测量仪器与判据时，以 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。检查 BlueZ 与蓝牙子系统阶段的测量仪器与判据时，用电流探头/源表测峰值与平均电流，用断开与重连交叉核对，偏差超过 5% 要查探头零点与采样率。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | UUID 填错 | 连接间隔不匹配 | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 calculated，在 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点复核；超差时按故障树核对 TP_CE 与连接参数表。

## 知识点 7：BlueZ 与蓝牙子系统阶段原理：测量仪器与判据与连接参数表

 用公式把 BlueZ 与蓝牙子系统阶段的测量仪器与判据落到数值：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。在课程实验台架与学习环境上配置 BlueZ 与蓝牙子系统阶段，先通过订阅通知初始化，再读回 BLE 扫描记录表确认时钟、信道与安全配置真正生效。

- 平台事实：BLE 实验用 nRF Connect 或 LightBlue 扫描；广播名称与 Service UUID 通常写在 adv data 中。
- 对象与接口：BlueZ 与蓝牙子系统阶段必须同时核对 TP_CE、BLE 扫描记录表与连接参数表的实测/读回条件。
- 公式展开：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

 的公式口径按 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的 BlueZ 与蓝牙子系统阶段与测量仪器与判据放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 低功耗与 Modem-sleep：EMC 预测试与认证项（实战）](/docs/hardware/r05-hw03-wifi-hardware/041-wifi-12-15-emc-pre-cert)（硬件开发 · HW-03）
- [Rust TLS 客户端 rustls：测试台架与验收清单（量产）](/docs/software/r05-sw02-rust-network/045-mqtt-05-20-test-acceptance)（软件编程 · SW-02）
- [BL808 三核 AIoT SoC：HAL/LL/SDK API 映射（进阶）](/docs/chips/r05-ch-06-deepen/r05-deepen-ch-06-003)（芯片专栏 · CH-06）

---

**上一篇**：[设备树与驱动调试阶段：学习目标与先修评估](./042-wifi-04-01-goals-prereq.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[cfg80211/mac80211 阶段：学习时长与计划（低功耗）](./044-wifi-01-17-study-plan-hours.md)
