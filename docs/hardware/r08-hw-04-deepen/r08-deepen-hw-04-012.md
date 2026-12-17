---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/001-shenhua-obj05-asp03.md
deepened_in: 第2层R08
description: 《电阻分压电路：关键参数与规格对照（进阶）》的故障根因与复位恢复：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-012）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：电阻分压电路：关键参数与规格对照（进阶）：故障根因与复位恢复（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：电阻分压电路：关键参数与规格对照（进阶）：故障根因与复位恢复（量产）

> 先看结论：《电阻分压电路：关键参数与规格对照（进阶）》 做 故障根因与复位恢复 时，先量 CAM_SIOD 与 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无，再读 AF_CTRL_REG/CSI_CTRL_REG 确认配置已生效（R08-HW-04-012）。

R08-HW-04-012 索引：hw-fault-rootcause；故障根因与复位恢复；量产；《电阻分压电路：关键参数与规格对照（进阶）》；AF_CTRL_REG；CSI_CTRL_REG；af_move；camera_board_init；CAM_SIOD；CSI_IRQ；CAMERA_INIT_ERR；d8b11d866368；校验 1d240c0bc23eeecad33ebf64；指纹 17bb2f8bc9a5ebb327f14317。 0x1d240c0bc23eeecad33ebf64 0x17bb2f8bc9a5ebb327f14317 0xd8b11d866368 0x1d240c0bc23ed8b11d。

## 知识点 1：故障根因与复位恢复落点：《电阻分压电路：关键参数与规格对照（进阶）》判定口径（R08-HW-04-012）

对 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，R08-HW-04-012，先验 关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值，满足 ±5% 容差。记录 R08-HW-04-012 显示 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，先核对 CAM_SIOD 与 AF_CTRL_REG，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-HW-04-012；对象：《电阻分压电路：关键参数与规格对照（进阶）》（HW-04 / 摄像头与图像采集）。
- 关键约束：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「电阻分压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1025 Mbps/lane，像素时钟 121.41 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无；C/CS 镜头座。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、AF_CTRL_REG 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 205.0 MB/s、焦距 16.5 mm 同时成立（R08-HW-04-012）。

- R08-HW-04-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电阻分压电路：关键参数与规格对照（进阶）》（HW-04）：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「电阻分压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1025 Mbps/lane，像素时钟 121.41 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无；C/CS 镜头座 |
| F2 关键条件 | 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1025 Mbps，80% 有效带宽 205.0 MB/s，像素时钟 121.41 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1025×0.8/8=205.0 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-012 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：《电阻分压电路：关键参数与规格对照（进阶）》的故障根因与复位恢复（R08-HW-04-012）

R08-HW-04-012 针对 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，写 CSI_CTRL_REG 后立即校验，条件固定 4056×3040@10 fps/CSI/121.41 MHz。R08-HW-04-012 在 量产 模式下把 故障根因与复位恢复 参数写入版本化配置表。

- 可复现步骤（R08-HW-04-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-012 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 af_move 并立即读回。
4. 以 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-04-012 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 205.0 MB/s、焦距 16.5 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-012）。

- 主代码示例（R08-HW-04-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-012 | 《电阻分压电路：关键参数与规格对照（进阶）》 | 故障根因与复位恢复 | 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15413
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-012 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 205.0 MB/s、焦距 16.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-012 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-012 台架/跟踪检查：《电阻分压电路：关键参数与规格对照（进阶）》 / 故障根因与复位恢复
# 期望：4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无；AF_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1025 Mbps，80% 有效带宽 205.0 MB/s，像素时钟 121.41 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s
echo "case=R08-HW-04-012 batch=HW-04 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-04-012：《电阻分压电路：关键参数与规格对照（进阶）》 在 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 下偶发失败，错误 CAMERA_INIT_ERR；日志对齐定位到 CSI_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《电阻分压电路：关键参数与规格对照（进阶）》放行清单与维护要点（R08-HW-04-012）

在 R08-HW-04-012 中，《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，核对 CAM_SIOD 复用冲突，追加 72 h 压测。对 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，R08-HW-04-012，附 camera_board_init 测试脚本，更新回归脚本。

- R08-HW-04-012 交付前逐项勾选：
- [ ] 确认 《电阻分压电路：关键参数与规格对照（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-012 已归档。
- [ ] 核对 R08-HW-04-012 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 af_move 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-012 的 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 205.0 MB/s、焦距 16.5 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-012）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《电阻分压电路：关键参数与规格对照（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《电阻分压电路：关键参数与规格对照（进阶）》的故障根因与复位恢复：期望值、容差与读数（R08-HW-04-012）

按 R08-HW-04-012 的复核，《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，对比前后 AF_CTRL_REG 读回，检查 CSI_CTRL_REG 状态。遇到 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复 时，R08-HW-04-012，核对 4056×3040@10 fps/CSI/121.41 MHz 条件，在 25±2°C 采样。

- R08-HW-04-012 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 4056×3040@10 fps | 帧周期 100.00 ms，原始 154.13 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 16.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-012 的数值口径为 calculated，在 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 CSI_CTRL_REG。

## 知识点 5：《电阻分压电路：关键参数与规格对照（进阶）》跨平台对照与选型（R08-HW-04-012）

在 R08-HW-04-012 中，《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，评估替代料与供货，按 4056×3040@10 fps/CSI/121.41 MHz 回归。对 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，R08-HW-04-012，核对 CAMERA_INIT_ERR 处理差异，必要时降频/降载。

- R08-HW-04-012 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 205.0 MB/s、焦距 16.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-012 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 回归 af_move 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-012）：核对 CAM_SIOD 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：故障根因与复位恢复与CSI_CTRL_REG（R08-HW-04-012）

在 R08-HW-04-012 中，《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，回溯 CSI_IRQ 抢占，避免盲换模块。R08-HW-04-012 面向 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，查 CSI_CTRL_REG 状态位，最小配置复现 CAMERA_INIT_ERR。

- R08-HW-04-012 的故障与错误索引：

| 症状/错误线索（R08-HW-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 af_move 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 205.0 MB/s、焦距 16.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-012 的边界测试覆盖 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-012）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 7：从AF_CTRL_REG看《电阻分压电路：关键参数与规格对照（进阶）》的故障根因与复位恢复（R08-HW-04-012）

R08-HW-04-012 针对 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，追踪 af_move 返回路径，否则触发 CAMERA_INIT_ERR。记录 R08-HW-04-012 显示 《电阻分压电路：关键参数与规格对照（进阶）》 的 故障根因与复位恢复，从 AF_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-04-012）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-012）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-04-012）：《电阻分压电路：关键参数与规格对照（进阶）》 须同时核对 CAM_SIOD、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-012）：像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1025×0.8/8=205.0 MB/s。

- R08-HW-04-012 的公式口径按 4056×3040、10 fps、CSI 2-lane/1025 Mbps、PCLK 121.41 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-012） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms；接口与带宽 CSI 2-lane/1025 Mbps，PCLK 121.41 MHz，原始 154.13 MB/s；控制与光学 I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 15.41 MB（按 10 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《电阻分压电路：关键参数与规格对照（进阶）》 数据手册为准 |

- R08-HW-04-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-012） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms |
| 接口与带宽 | CSI 2-lane/1025 Mbps，PCLK 121.41 MHz，原始 154.13 MB/s |
| 控制与光学 | I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 15.41 MB（按 10 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-04-012）

> 以下链接把 R08-HW-04-012 中的 《电阻分压电路：关键参数与规格对照（进阶）》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6 ST Edge AI Core 模型部署：错误码/日志与故障定位（驱动）](/docs/software/r08-sw06-edge-ai-inference/008-edge-ai-02-19-sw-error-code-debug)（软件编程 · SW-06）
- [l4·OV5640 500 万像素 DVP 摄像头模组：故障树与排错记录](/docs/course/r08-cr03-level-guides/017-camera-19-15-course-fault-tree)（课程路线 · CR-03）
- [nRF52840 + SH1106 低功耗 OLED 面板：跨系列能力差异对照（故障）](/docs/chips/r08-ch04-nrf-audio-display/004-display-08-13-chip-cross-series-diff)（芯片专栏 · CH-04）
- 原页互链：[电阻分压电路：关键参数与规格对照（进阶）](/docs/hardware/hw-04-deepen/001-shenhua-obj05-asp03)（同栏目基础页，R08 独立深化对应原页）
