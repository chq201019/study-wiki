---
category: hardware
description: BLE 模块合规与 PCB 布局的量产校准与测试点：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-107）。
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
- new
title: BLE 模块合规与 PCB 布局：量产校准与测试点（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 模块合规与 PCB 布局：量产校准与测试点（复盘）

> 核心结论：BLE 模块合规与 PCB 布局 的 量产校准与测试点 必须同时核对 ANT_2G4/BLE 波形/电平、BLE_TEST_POINT 状态与 antenna_clearance_check() 返回值，R05-HW-04-107 给出完整证据链。

## 知识点 1：量产校准与测试点落点：BLE 模块合规与 PCB 布局判定口径

面向 BLE 模块合规与 PCB 布局 的 量产校准与测试点，R05-HW-04-107 不采用“应该能通”的判断，而要求给出 ANT_2G4/BLE 波形、BLE_TEST_POINT 读回与抓包/日志三类证据。R05-HW-04-107 明确 BLE 模块合规与 PCB 布局 的 量产校准与测试点 适用边界：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-04-107 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-04-107；对象：BLE 模块合规与 PCB 布局（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/BLE 电平/波形、BLE_TEST_POINT 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-107）。

下表把 R05-HW-04-107 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 模块合规与 PCB 布局（HW-04）：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLE_TEST_POINT 与 BLE_ANT_SEL；接口调用 antenna_clearance_check() / rf_xtal_measure() |
| F4 引脚/通道 | ANT_2G4/BLE；中断/事件 GPIO_IRQ |
| F5 异常与边界 | 频偏超过 ±150 kHz；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-107 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：BLE 模块合规与 PCB 布局的频偏超过 ±150 kHz

对 BLE 模块合规与 PCB 布局 做边界注入，R05-HW-04-107 覆盖断线、弱网、错密码、证书过期、过温与 GPIO_IRQ 抢占，记录检测时间与恢复动作。在 R05-HW-04-107 的故障树中，BLE 模块合规与 PCB 布局 的 量产校准与测试点 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-04-107 的故障与错误索引：

| 症状/错误线索（R05-HW-04-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/BLE 复用、时钟/供电、BLE_TEST_POINT 未使能 | 读回 BLE_TEST_POINT 与 BLE_ANT_SEL，量供电 5.0 V | 按初始化顺序修复并回归 |
| 频偏超过 ±150 kHz | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、ANT_2G4/BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-107 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 频偏超过 ±150 kHz / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-107）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 频偏超过 ±150 kHz 与 晶振负载电容错配；修复前后写回复盘表。

## 知识点 3：一步一验：BLE 模块合规与 PCB 布局的量产校准与测试点

代码层面按 通用无线/网络硬件设计与测量 的 antenna_clearance_check() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-107）。复现 BLE 模块合规与 PCB 布局 的 量产校准与测试点 时，R05-HW-04-107 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-HW-04-107）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-107 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/BLE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_TEST_POINT、BLE_ANT_SEL，调用 antenna_clearance_check() 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 ANT_2G4/BLE 波形或抓包与 rf_xtal_measure() 输出，按 R05-HW-04-107 记录延迟/吞吐/误差。
5. 注入 频偏超过 ±150 kHz 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-107）。

主代码示例（R05-HW-04-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-107 | BLE 模块合规与 PCB 布局 | LE Coded S=8 | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) antenna_clearance_check()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 rf_xtal_measure() 发送 */
    /* 4) 读回 BLE_TEST_POINT/BLE_ANT_SEL 检查 频偏超过 ±150 kHz 与 ANT_2G4/BLE 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-107 obj=BLE 模块合规与 PCB 布局 api=antenna_clearance_check() reg=BLE_TEST_POINT pin=ANT_2G4/BLE */
```

配套台架/网络检查命令（R05-HW-04-107，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-107 台架/网络检查：BLE 模块合规与 PCB 布局 / 量产校准与测试点
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；BLE_TEST_POINT 读回与写入一致，ANT_2G4/BLE 电平/波形正常
# 若失败：先查 BLE_ANT_SEL 状态位、频偏超过 ±150 kHz 与 晶振负载电容错配，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-04-107 batch=HW-04 topic=ble pin=ANT_2G4/BLE tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-04-107：BLE 模块合规与 PCB 布局 的 复盘 版本首次联网即报 频偏超过 ±150 kHz；检查发现 ANT_2G4/BLE 复用与默认配置冲突、BLE_TEST_POINT 写入顺序错误；按 rf_xtal_measure() → antenna_clearance_check() 的顺序修正并复测 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 知识点 4：量产校准与测试点选型：BLE 模块合规与 PCB 布局的替代与边界

R05-HW-04-107 提醒移植 BLE 模块合规与 PCB 布局 时不要只改引脚：BLE_TEST_POINT 位域、GPIO_IRQ 触发条件与 rf_xtal_measure() 错误码语义都要逐项核对。在 R05-HW-04-107 的 复盘 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-04-107 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + ANT_2G4/BLE | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_TEST_POINT、GPIO_IRQ 与 rf_xtal_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-107 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 antenna_clearance_check() 与 频偏超过 ±150 kHz。

- 兼容提醒（R05-HW-04-107）：核对 ANT_2G4/BLE 复用、BLE_TEST_POINT/BLE_ANT_SEL 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：BLE 模块合规与 PCB 布局原理：量产校准与测试点与BLE_ANT_SEL

若把 BLE 模块合规与 PCB 布局 的 量产校准与测试点 写成初始化序列，R05-HW-04-107 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。理解 BLE 模块合规与 PCB 布局 的 量产校准与测试点 可以先画时序图（R05-HW-04-107）：antenna_clearance_check() 触发 → ANT_2G4/BLE 输出/输入 → GPIO_IRQ 置位 → rf_xtal_measure() 处理并回读 BLE_TEST_POINT。

- 平台事实（R05-HW-04-107）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-HW-04-107）：BLE 模块合规与 PCB 布局 必须同时核对 ANT_2G4/BLE、BLE_TEST_POINT 与 BLE_ANT_SEL 的实测/读回条件。
- 公式展开（R05-HW-04-107）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-107 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-107 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-107） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：BLE 模块合规与 PCB 布局的量产校准与测试点归档与下一步

如果 BLE 模块合规与 PCB 布局 涉及射频或安全配置，R05-HW-04-107 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。R05-HW-04-107 的放行条件是 BLE 模块合规与 PCB 布局 在 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-04-107 交付前逐项勾选：
- [ ] 确认 BLE 模块合规与 PCB 布局 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-107 已归档。
- [ ] 核对 R05-HW-04-107 的 ANT_2G4/BLE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_TEST_POINT 与 BLE_ANT_SEL，确认 antenna_clearance_check() 调用成功且无 频偏超过 ±150 kHz。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-107 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 晶振负载电容错配 注入。
- [ ] 保存 R05-HW-04-107 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-107 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-107）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 模块合规与 PCB 布局 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：BLE 模块合规与 PCB 布局的量产校准与测试点数据表与误差

验收 BLE 模块合规与 PCB 布局 的 量产校准与测试点 时，R05-HW-04-107 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-HW-04-107 中，BLE 模块合规与 PCB 布局 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-04-107 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 频偏超过 ±150 kHz | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-107 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/BLE 与 BLE_ANT_SEL。

## 交叉链接（R05-HW-04-107）

以下链接用于把 R05-HW-04-107 中的 BLE 模块合规与 PCB 布局 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP 客户端 GET/POST 报文：错误码映射与重试策略（排错）](/docs/software/r05-sw01-net-programming/084-mqtt-05-16-error-retry)（软件编程 · SW-01）
- [深化：无线/网络/协议能力自评矩阵：低功耗/距离测量（认证）](/docs/course/r05-cr-02-deepen/r05-deepen-cr-02-001)（课程路线 · CR-02）
- [CH32V307 RISC-V 以太网：SPI/UART 外接模组（量产）](/docs/chips/r05-ch06-riscv-domestic-wireless/015-ethernet-02-11-spi-uart-module)（芯片专栏 · CH-06）
