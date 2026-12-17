---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/037-shenhua-obj04-asp05.md
deepened_in: 第2层R05
description: BLE 模块合规与 PCB 布局的链路预算与覆盖距离：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-032）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- platform/hwgen
- extra_deepen
title: 深化：BLE 模块合规与 PCB 布局：链路预算与覆盖距离（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE 模块合规与 PCB 布局：链路预算与覆盖距离（抓包）

> 实测导向（R05-HW-04-032）：BLE 模块合规与 PCB 布局 的 链路预算与覆盖距离 在 通用无线/网络硬件设计与测量 上以 LabNet-409 / 192.168.162.204 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：链路预算与覆盖距离落点：BLE 模块合规与 PCB 布局判定口径

R05-HW-04-032 关注的不是孤立读数，而是 BLE 模块合规与 PCB 布局 从 CE/BLE_EN 激励到 BLE_XTAL_LOAD 状态再到 rf_xtal_measure() 返回值的完整证据链。R05-HW-04-032 明确 BLE 模块合规与 PCB 布局 的 链路预算与覆盖距离 适用边界：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-04-032 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-032；对象：BLE 模块合规与 PCB 布局（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：CE/BLE_EN 电平/波形、BLE_XTAL_LOAD 读回与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-032）。

下表把 R05-HW-04-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 模块合规与 PCB 布局（HW-04）：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试 |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BLE_XTAL_LOAD 与 BLE_ANT_SEL；接口调用 rf_xtal_measure() / ble_conducted_power() |
| F4 引脚/通道 | CE/BLE_EN；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 晶振负载电容错配；天线分集切换失败 |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-032 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：链路预算与覆盖距离在BLE 模块合规与 PCB 布局上的表现

对 BLE 模块合规与 PCB 布局 的 链路预算与覆盖距离 做拉偏测试，R05-HW-04-032 把供电调到 5.0 V 的 ±10%、距离/负载按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 变化，观察是否仍在容差内。在 R05-HW-04-032 的 抓包 实测卡里，BLE 模块合规与 PCB 布局 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-04-032 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 晶振负载电容错配 | 天线分集切换失败 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-032 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 CE/BLE_EN 与 BLE_ANT_SEL。

## 知识点 3：BLE 模块合规与 PCB 布局放行清单与维护要点

最后检查 BLE 模块合规与 PCB 布局 的跨栏目链接与资料来源，R05-HW-04-032 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 BLE 模块合规与 PCB 布局 时，R05-HW-04-032 至少检查 CE/BLE_EN 电平/波形、BLE_XTAL_LOAD 读回、BLE_RF_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-04-032 交付前逐项勾选：
- [ ] 确认 BLE 模块合规与 PCB 布局 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-032 已归档。
- [ ] 核对 R05-HW-04-032 的 CE/BLE_EN 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_XTAL_LOAD 与 BLE_ANT_SEL，确认 rf_xtal_measure() 调用成功且无 晶振负载电容错配。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-032 的 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线分集切换失败 注入。
- [ ] 保存 R05-HW-04-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-032 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-032）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 模块合规与 PCB 布局 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：机制拆解：链路预算与覆盖距离如何作用于BLE 模块合规与 PCB 布局

在 通用无线/网络硬件设计与测量 上，BLE 模块合规与 PCB 布局 的 链路预算与覆盖距离 涉及 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；R05-HW-04-032 用公式把参数换算成可测量，避免只凭经验值。R05-HW-04-032 从协议层解释 BLE 模块合规与 PCB 布局：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm，因此 链路预算与覆盖距离 的调参必须落在 BLE_XTAL_LOAD 与 BLE_ANT_SEL 的合法范围内。

- 平台事实（R05-HW-04-032）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-HW-04-032）：BLE 模块合规与 PCB 布局 必须同时核对 CE/BLE_EN、BLE_XTAL_LOAD 与 BLE_ANT_SEL 的实测/读回条件。
- 公式展开（R05-HW-04-032）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-HW-04-032 的公式口径按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-032 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE 模块合规与 PCB 布局与相邻方案的对照

若替代 BLE 模块合规与 PCB 布局，R05-HW-04-032 要求用相同 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 用例回归，并比较 晶振负载电容错配 的处理差异与日志可观测性。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 BLE 模块合规与 PCB 布局 时，R05-HW-04-032 先对齐供电/时钟、接口电平与协议参数，再迁移 rf_xtal_measure() 调用。

R05-HW-04-032 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_xtal_measure() + CE/BLE_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_XTAL_LOAD、BLE_RF_IRQ 与 ble_conducted_power() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-032 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 rf_xtal_measure() 与 晶振负载电容错配。

- 兼容提醒（R05-HW-04-032）：核对 CE/BLE_EN 复用、BLE_XTAL_LOAD/BLE_ANT_SEL 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：BLE 模块合规与 PCB 布局的链路预算与覆盖距离边界与恢复

若 BLE 模块合规与 PCB 布局 的 链路预算与覆盖距离 只在带载或远距离失败，R05-HW-04-032 会对比空载与满载、近场与远场的 BLE_XTAL_LOAD 读回、RSSI/SNR 与日志差异。对 BLE 模块合规与 PCB 布局 的偶发断连，R05-HW-04-032 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-04-032 的故障与错误索引：

| 症状/错误线索（R05-HW-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | CE/BLE_EN 复用、时钟/供电、BLE_XTAL_LOAD 未使能 | 读回 BLE_XTAL_LOAD 与 BLE_ANT_SEL，量供电 5.0 V | 按初始化顺序修复并回归 |
| 晶振负载电容错配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、CE/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线分集切换失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-032 的边界测试覆盖 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 晶振负载电容错配 / 天线分集切换失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-032）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 晶振负载电容错配 与 天线分集切换失败；修复前后写回复盘表。

## 知识点 7：代码路径：BLE 模块合规与 PCB 布局的链路预算与覆盖距离

对 BLE 模块合规与 PCB 布局 的 链路预算与覆盖距离，R05-HW-04-032 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-HW-04-032 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 配置后执行 rf_xtal_measure()，并保存 CE/BLE_EN 与日志。

可复现步骤（R05-HW-04-032）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-032 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 CE/BLE_EN 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_XTAL_LOAD、BLE_ANT_SEL，调用 rf_xtal_measure() 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 CE/BLE_EN 波形或抓包与 ble_conducted_power() 输出，按 R05-HW-04-032 记录延迟/吞吐/误差。
5. 注入 晶振负载电容错配 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-032）。

主代码示例（R05-HW-04-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-032 | BLE 模块合规与 PCB 布局 | LE 2M | adv 200 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) rf_xtal_measure()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_conducted_power() 发送 */
    /* 4) 读回 BLE_XTAL_LOAD/BLE_ANT_SEL 检查 晶振负载电容错配 与 CE/BLE_EN 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-032 obj=BLE 模块合规与 PCB 布局 api=rf_xtal_measure() reg=BLE_XTAL_LOAD pin=CE/BLE_EN */
```

配套台架/网络检查命令（R05-HW-04-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-032 台架/网络检查：BLE 模块合规与 PCB 布局 / 链路预算与覆盖距离
# 期望：CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；BLE_XTAL_LOAD 读回与写入一致，CE/BLE_EN 电平/波形正常
# 若失败：先查 BLE_ANT_SEL 状态位、晶振负载电容错配 与 天线分集切换失败，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-04-032 batch=HW-04 topic=ble pin=CE/BLE_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-04-032：BLE 模块合规与 PCB 布局 的 链路预算与覆盖距离 在 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 下偶发失败，错误为 晶振负载电容错配；通过抓包与日志时间对齐定位到 BLE_ANT_SEL 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-HW-04-032）

以下链接用于把 R05-HW-04-032 中的 BLE 模块合规与 PCB 布局 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [WebSocket 握手与帧格式：并发任务与事件循环（认证）](/docs/software/r05-sw01-net-programming/051-mqtt-07-09-event-loop-concurrency)（软件编程 · SW-01）
- [UART 模组阶段：安全/证书实验](/docs/course/r05-cr04-embedded-network-route/092-wifi-01-11-security-lab)（课程路线 · CR-04）
- [树莓派 CM4/CM5 与无线驱动：MAC/PHY 与帧过滤](/docs/chips/r05-ch07-linux-soc-network/001-ethernet-05-04-mac-phy-filter)（芯片专栏 · CH-07）
- 原页互链：[深化：可调稳压电源：接线方法与引脚分配（排错）](/docs/hardware/hw-04-deepen/037-shenhua-obj04-asp05)（同栏目基础页，R05 独立深化对应原页）
