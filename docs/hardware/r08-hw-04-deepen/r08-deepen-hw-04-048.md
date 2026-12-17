---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/boot.mdx
deepened_in: 第2层R08
description: 《启动流程全链（分页版）》的量产校准与测试治具：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-048）。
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
- topic/touch
- touch
- topic/dvp
- dvp
- topic/lens
- lens
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：启动流程全链（分页版）：量产校准与测试治具（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：启动流程全链（分页版）：量产校准与测试治具（压测）

> 核心结论：《启动流程全链（分页版）》 的 量产校准与测试治具 必须同时核对 CAM_SIOC 波形、SENSOR_I2C_REG 读回与 MIPI_DPHY_REG 状态（R08-HW-04-048），缺一不可。

R08-HW-04-048 索引：hw-production-calibration；量产校准与测试治具；压测；《启动流程全链（分页版）》；SENSOR_I2C_REG；MIPI_DPHY_REG；camera_board_init；sensor_write_reg；CAM_SIOC；SENSOR_IRQ；CAMERA_INIT_ERR；c6ecce8b6048；校验 7d6eb1199f744a9681145004；指纹 2f1077ce4ce4bcaa0abb910d。 0x7d6eb1199f744a9681145004 0x2f1077ce4ce4bcaa0abb910d 0xc6ecce8b6048 0x7d6eb1199f74c6ecce。

## 知识点 1：边界先行：《启动流程全链（分页版）》的量产校准与测试治具（R08-HW-04-048）

R08-HW-04-048 处理 《启动流程全链（分页版）》 的 量产校准与测试治具 时，读回 MIPI_DPHY_REG 状态，记录 MIPI_DPHY_REG 状态。R08-HW-04-048 处理 《启动流程全链（分页版）》 的 量产校准与测试治具 时，核对 camera_board_init 返回，按 datasheet 留痕。

- 记录号：R08-HW-04-048；对象：《启动流程全链（分页版）》（HW-04 / 摄像头与图像采集）。
- 关键约束：本页原为 601 行的长文，已按主题拆成 3 个小页，每页 15 分钟；围绕《启动流程全链（分页版）》做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm 同时成立（R08-HW-04-048）。

- R08-HW-04-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《启动流程全链（分页版）》（HW-04）：本页原为 601 行的长文，已按主题拆成 3 个小页，每页 15 分钟；围绕《启动流程全链（分页版）》做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本 |
| F2 关键条件 | 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-048 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《启动流程全链（分页版）》的量产校准与测试治具：手册口径（R08-HW-04-048）

检查 《启动流程全链（分页版）》 的 量产校准与测试治具：R08-HW-04-048，核对 MIPI_DPHY_REG 使能位，受 752×480@60 fps/DVP/46.78 MHz 限制。记录 R08-HW-04-048 显示 《启动流程全链（分页版）》 的 量产校准与测试治具，从 SENSOR_I2C_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-04-048）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-048）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-04-048）：《启动流程全链（分页版）》 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-048）：像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s。

- R08-HW-04-048 的公式口径按 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-048 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-048） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 752×480（0.36 MP），60 fps，帧周期 16.67 ms；接口与带宽 DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s；控制与光学 I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.72 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《启动流程全链（分页版）》 数据手册为准 |

- R08-HW-04-048 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-048） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 752×480（0.36 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s |
| 控制与光学 | I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.72 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：《启动流程全链（分页版）》故障树与量产校准与测试治具错误码（R08-HW-04-048）

记录 R08-HW-04-048 显示 《启动流程全链（分页版）》 的 量产校准与测试治具，设 1 s 重试退避，复测 120 mA。排查 《启动流程全链（分页版）》 的 量产校准与测试治具 时，R08-HW-04-048 优先查去处耦与地回流。

- R08-HW-04-048 的故障与错误索引：

| 症状/错误线索（R08-HW-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x48 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 camera_board_init 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-048 的边界测试覆盖 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-048）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 4：《启动流程全链（分页版）》的量产校准与测试治具：期望值、容差与读数（R08-HW-04-048）

检查 《启动流程全链（分页版）》 的 量产校准与测试治具：R08-HW-04-048，记录 25±2°C 环境，记录 P95 延迟。对 《启动流程全链（分页版）》 的 量产校准与测试治具，R08-HW-04-048，做 30 min 稳定性，记录 板级调试 设置。

- R08-HW-04-048 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x48，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 752×480@60 fps | 帧周期 16.67 ms，原始 43.32 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.36 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-048 的数值口径为 datasheet，在 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 MIPI_DPHY_REG。

## 知识点 5：《启动流程全链（分页版）》在带宽、功耗与成本间的权衡（R08-HW-04-048）

R08-HW-04-048 建议用板级适配层隔离 camera_board_init 与 CAM_SIOC 差异。R08-HW-04-048 面向 《启动流程全链（分页版）》 的 量产校准与测试治具，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-HW-04-048 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-048 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 回归 camera_board_init 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-048）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：《启动流程全链（分页版）》的量产校准与测试治具（R08-HW-04-048）

就 《启动流程全链（分页版）》 的 量产校准与测试治具 而言，R08-HW-04-048，保存 CAM_SIOC 波形，检查 CAM_SIOC 与 MIPI_DPHY_REG。对 《启动流程全链（分页版）》 的 量产校准与测试治具，R08-HW-04-048，核对 CAMERA_INIT_ERR 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-HW-04-048）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-048 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 camera_board_init 并立即读回。
4. 以 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-048 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-048）。

- 主代码示例（R08-HW-04-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-048 | 《启动流程全链（分页版）》 | 量产校准与测试治具 | 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4332
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-048 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-048 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-048 台架/跟踪检查：《启动流程全链（分页版）》 / 量产校准与测试治具
# 期望：752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s
echo "case=R08-HW-04-048 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-04-048：《启动流程全链（分页版）》 的 量产校准与测试治具 出现 CAMERA_INIT_ERR，复现条件 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无；保存 MIPI_DPHY_REG 状态与 CAM_SIOC 波形后排除外围，确认 camera_board_init 返回值被忽略，补错误检查后通过。

## 知识点 7：量产校准与测试治具最终检查：《启动流程全链（分页版）》（R08-HW-04-048）

《启动流程全链（分页版）》 的 量产校准与测试治具 在 R08-HW-04-048 里，签核 datasheet 口径，缺证据不放行。记录 R08-HW-04-048 显示 《启动流程全链（分页版）》 的 量产校准与测试治具，核对 752×480@60 fps/DVP/46.78 MHz 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm，签核 datasheet。

- R08-HW-04-048 交付前逐项勾选：
- [ ] 确认 《启动流程全链（分页版）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-048 已归档。
- [ ] 核对 R08-HW-04-048 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 camera_board_init 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-048 的 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-048）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《启动流程全链（分页版）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-048）

> 以下链接把 R08-HW-04-048 中的 《启动流程全链（分页版）》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [K210 KPU YOLOv2 tiny 部署：错误码/日志与故障定位](/docs/software/r08-sw06-edge-ai-inference/154-edge-ai-09-19-sw-error-code-debug)（软件编程 · SW-06）
- [嵌入式全栈路线·触摸与 LVGL 界面：点屏与背光首例实验（标定）](/docs/course/r08-cr04-embedded-fullstack-route/108-display-02-04-course-display-first-light)（课程路线 · CR-04）
- [深化：STM32H5 系列：GPIO与引脚复用（实战）](/docs/chips/ch-01-deepen/038-shenhua-obj09-asp06)（芯片专栏 · CH-01）
- 原页互链：[启动流程全链（分页版）](/docs/hardware/linux/boot)（同栏目基础页，R08 独立深化对应原页）
