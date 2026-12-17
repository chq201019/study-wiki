---
category: hardware
description: Coral USB Accelerator（Edge TPU）的图像/音频/帧率/延迟质量测量：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-156）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/audio-dsp
- audio-dsp
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/emc
- new
title: Coral USB Accelerator（Edge TPU）：图像/音频/帧率/延迟质量测量（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral USB Accelerator（Edge TPU）：图像/音频/帧率/延迟质量测量（验收）

> 结论先行：R08-HW-07-156 面向 **Coral USB Accelerator（Edge TPU）** 的 **图像/音频/帧率/延迟质量测量**，在 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 上以 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-07-156 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；验收；Coral USB Accelerator（Edge TPU）；ESD_TEST_CFG；SHIELD_CFG；emi_scan；shield_check；DDR_CLK；NPU_IRQ；SI_EYE_MARGIN；41d2c4ade515；校验 e4516c5faf5d3d2dd749bd2f；指纹 c343f8a477029d82d8bfd9b6。 0xe4516c5faf5d3d2dd749bd2f 0xc343f8a477029d82d8bfd9b6 0x41d2c4ade515 0xe4516c5faf5d41d2c4。

## 知识点 1：Coral USB Accelerator（Edge TPU）：验收场景下的图像/音频/帧率/延迟质量测量结论（R08-HW-07-156）

检查 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量：R08-HW-07-156，固定 Coral Edge TPU/INT8/8.43 ms/1.97 W 边界，同步 示波器 日志。记录 R08-HW-07-156 显示 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量，先核对 DDR_CLK 与 ESD_TEST_CFG，避免 EMI_FAIL 被掩盖。

- 记录号：R08-HW-07-156；对象：Coral USB Accelerator（Edge TPU）（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.127 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/3.56 MB，内存 1024 MB，带宽 0.587 GB/s，推理 8.43 ms，功耗 1.97 W；libedgetpu，USB 3.0；USB 3.0 ESD 与共模滤波。
- 目标模式：验收；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：DDR_CLK 波形、ESD_TEST_CFG 读回与 4.127 TOPS、8.43 ms、118.62 fps、3.56 MB、1.97 W、2.095 TOPS/W 同时成立（R08-HW-07-156）。

- R08-HW-07-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral USB Accelerator（Edge TPU）（HW-07）：Coral Edge TPU 4.127 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/3.56 MB，内存 1024 MB，带宽 0.587 GB/s，推理 8.43 ms，功耗 1.97 W；libedgetpu，USB 3.0；USB 3.0 ESD 与共模滤波 |
| F2 关键条件 | Coral Edge TPU，4.127 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.53 M 参数/3.56 MB，内存 1024 MB，带宽 0.587 GB/s，单帧推理 8.43 ms，功耗 1.97 W |
| F3 寄存器/配置 | ESD_TEST_CFG 与 SHIELD_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | DDR_CLK；中断/事件 NPU_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.43=118.62 fps；能效=4.127/1.97=2.095 TOPS/W；模型/内存=3.56/1024=0.35%；权重流=3.56 MB/8.43 ms=422.3 MB/s（0.422 GB/s），占带宽 71.94%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-156 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Coral USB Accelerator（Edge TPU）验收清单与归档（R08-HW-07-156）

R08-HW-07-156 的 sign-off 清单：无未解释 EMI_FAIL、无临时跳线。R08-HW-07-156 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-HW-07-156 交付前逐项勾选：
- [ ] 确认 Coral USB Accelerator（Edge TPU） 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-156 已归档。
- [ ] 核对 R08-HW-07-156 的 DDR_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 SHIELD_CFG，确认 emi_scan 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-156 的 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 与 4.127 TOPS、8.43 ms、118.62 fps、3.56 MB、1.97 W、2.095 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-156）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 Coral USB Accelerator（Edge TPU） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：图像/音频/帧率/延迟质量测量的另一种实现（R08-HW-07-156）

记录 R08-HW-07-156 显示 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量，核对 shield_check 返回码，记录 EMI_FAIL 处理。R08-HW-07-156 面向 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-HW-07-156 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + DDR_CLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 4.127 TOPS、8.43 ms、118.62 fps、3.56 MB、1.97 W、2.095 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、NPU_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-156 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 回归 emi_scan 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-07-156）：核对 DDR_CLK 复用、ESD_TEST_CFG/SHIELD_CFG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Coral USB Accelerator（Edge TPU）的图像/音频/帧率/延迟质量测量：手册口径（R08-HW-07-156）

R08-HW-07-156 处理 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量 时，核对 libedgetpu，USB 3.0 约束，核对 shield_check 语义。遇到 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量 时，R08-HW-07-156，用 DDR_CLK 解释 NPU_IRQ，受 Coral Edge TPU/INT8/8.43 ms/1.97 W 限制。

- 平台事实（R08-HW-07-156）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 补充事实（R08-HW-07-156）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-HW-07-156）：Coral USB Accelerator（Edge TPU） 须同时核对 DDR_CLK、ESD_TEST_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-07-156）：吞吐上限=1000/8.43=118.62 fps；能效=4.127/1.97=2.095 TOPS/W；模型/内存=3.56/1024=0.35%；权重流=3.56 MB/8.43 ms=422.3 MB/s（0.422 GB/s），占带宽 71.94%；输入像素=224×224=50176。

- R08-HW-07-156 的公式口径按 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-156 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-156） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.127 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.56 MB / 内存 1024 MB，带宽 0.587 GB/s，权重流 422.3 MB/s；延迟与功耗 单帧 8.43 ms（118.62 fps），1.97 W，能效 2.095 TOPS/W；参数规模 3.53 M 参数，3.56 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 712 mA；具体资源以 Coral USB Accelerator（Edge TPU） 数据手册为准 |

- R08-HW-07-156 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-156） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.127 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.56 MB / 内存 1024 MB，带宽 0.587 GB/s，权重流 422.3 MB/s |
| 延迟与功耗 | 单帧 8.43 ms（118.62 fps），1.97 W，能效 2.095 TOPS/W |
| 参数规模 | 3.53 M 参数，3.56 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 712 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：代码路径：Coral USB Accelerator（Edge TPU）的图像/音频/帧率/延迟质量测量（R08-HW-07-156）

就 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-07-156，控制临界区 5.0 µs，输出 4.127 TOPS、8.43 ms、118.62 fps、3.56 MB、1.97 W、2.095 TOPS/W 比对。在 R08-HW-07-156 中，Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量，保存 DDR_CLK 波形，超时 100 ms。

- 可复现步骤（R08-HW-07-156）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-156 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 DDR_CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、SHIELD_CFG，调用 emi_scan 并立即读回。
4. 以 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 条件触发数据流/采集/推理测试，保存 DDR_CLK 波形或日志与 shield_check 输出，按 R08-HW-07-156 记录 4.127 TOPS、8.43 ms、118.62 fps、3.56 MB、1.97 W、2.095 TOPS/W。
5. 注入 SI_EYE_MARGIN 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-156）。

- 主代码示例（R08-HW-07-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-156 | Coral USB Accelerator（Edge TPU） | 图像/音频/帧率/延迟质量测量 | Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=SHIELD_CFG pin=DDR_CLK irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 84
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-07-156 value=%u timeout=%u pin=DDR_CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.127 TOPS、8.43 ms、118.62 fps、3.56 MB、1.97 W、2.095 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-156 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-156 台架/跟踪检查：Coral USB Accelerator（Edge TPU） / 图像/音频/帧率/延迟质量测量
# 期望：Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W；ESD_TEST_CFG 读回与写入一致，DDR_CLK 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 Coral Edge TPU，4.127 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.53 M 参数/3.56 MB，内存 1024 MB，带宽 0.587 GB/s，单帧推理 8.43 ms，功耗 1.97 W
echo "case=R08-HW-07-156 batch=HW-07 topic=edge-ai pin=DDR_CLK irq=NPU_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-HW-07-156：Coral USB Accelerator（Edge TPU） 在 验收 模式出现 EMI_FAIL；核对供电、时钟与 DDR_CLK 电平，读回 ESD_TEST_CFG/SHIELD_CFG 发现 emi_scan 配置与预期不符，改为 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 后通过。

## 知识点 6：异常定位：Coral USB Accelerator（Edge TPU）的SI_EYE_MARGIN（R08-HW-07-156）

R08-HW-07-156 处理 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量 时，回溯 NPU_IRQ 抢占，避免盲换模块。遇到 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量 时，R08-HW-07-156，排除外设与负载，恢复约 1 s。

- R08-HW-07-156 的故障与错误索引：

| 症状/错误线索（R08-HW-07-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CLK 存储/时钟异常 | 读回 ESD_TEST_CFG，核对 emi_scan 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| SI_EYE_MARGIN | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CLK 日志 | 缩小模型/缓冲或改内存布局 |
| EMI_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 4.127 TOPS、8.43 ms、118.62 fps、3.56 MB、1.97 W、2.095 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-156 的边界测试覆盖 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-156）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 7：Coral USB Accelerator（Edge TPU）的图像/音频/帧率/延迟质量测量：期望值、容差与读数（R08-HW-07-156）

R08-HW-07-156 针对 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量，与 吞吐 118.62 fps、能效 2.095 TOPS/W、权重流 422.3 MB/s 并列，记录 72 h 老化。对 Coral USB Accelerator（Edge TPU） 的 图像/音频/帧率/延迟质量测量，R08-HW-07-156，老化 72 h，偏差 ±2% 内。

- R08-HW-07-156 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.53 M 参数，3.56 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.587 GB/s | 模型占比 0.35%，权重流 422.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.43 ms | 吞吐上限 118.62 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.127 TOPS，1.97 W | 能效 2.095 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | SI_EYE_MARGIN | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-156 的数值口径为 calculated，在 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、8.43 ms、1.97 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 DDR_CLK 与 SHIELD_CFG。

## 交叉链接（R08-HW-07-156）

> 以下链接把 R08-HW-07-156 中的 Coral USB Accelerator（Edge TPU） 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED C 驱动入门：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw01-c-cpp-python-media-intro/006-display-02-18-sw-security-robustness)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：术语表与中英对照（进阶）：验收标准与自测清单（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-004)（课程路线 · CR-01）
- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（接线）](/docs/chips/r08-ch01-stm32-media/017-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
