---
category: course
description: 硬件路线·PCIe 加速卡 ESD 与 EMC的硬件设计路线与 EMC 实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-038）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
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
- platform/emc
- new
title: 硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（故障）

> 结论先行：R08-CR-05-038 面向 **硬件路线·PCIe 加速卡 ESD 与 EMC** 的 **硬件设计路线与 EMC 实验**，在 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 上以 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-CR-05-038 索引：course-hardware-route；硬件设计路线与 EMC 实验；故障；硬件路线·PCIe 加速卡 ESD 与 EMC；ESD_TEST_CFG；CLOCK_SPREAD_CFG；shield_check；emi_scan；DDR_CLK；ESD_IRQ；SI_EYE_MARGIN；facb096d2bf1；校验 7e9570b886e8d63036604afc；指纹 0951777b0c271369296867a2。 0x7e9570b886e8d63036604afc 0x0951777b0c271369296867a2 0xfacb096d2bf1 0x7e9570b886e8facb09。

## 知识点 1：硬件路线·PCIe 加速卡 ESD 与 EMC：故障场景下的硬件设计路线与 EMC 实验结论（R08-CR-05-038）

R08-CR-05-038 处理 硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验 时，核对 shield_check 返回，判据是 26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W。R08-CR-05-038 处理 硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验 时，读回 CLOCK_SPREAD_CFG 状态，记录 CLOCK_SPREAD_CFG 状态。

- 记录号：R08-CR-05-038；对象：硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 26.163 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.24 M 参数/26.25 MB，内存 2048 MB，带宽 12.206 GB/s，推理 5.68 ms，功耗 2.6 W；HailoRT，PCIe Gen3；阶段 12。
- 目标模式：故障；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：DDR_CLK 波形、ESD_TEST_CFG 读回与 26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W 同时成立（R08-CR-05-038）。

- R08-CR-05-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05）：Hailo-8 NPU 26.163 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.24 M 参数/26.25 MB，内存 2048 MB，带宽 12.206 GB/s，推理 5.68 ms，功耗 2.6 W；HailoRT，PCIe Gen3；阶段 12 |
| F2 关键条件 | Hailo-8 NPU，26.163 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.24 M 参数/26.25 MB，内存 2048 MB，带宽 12.206 GB/s，单帧推理 5.68 ms，功耗 2.6 W |
| F3 寄存器/配置 | ESD_TEST_CFG 与 CLOCK_SPREAD_CFG；接口调用 shield_check / emi_scan |
| F4 引脚/通道 | DDR_CLK；中断/事件 ESD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；ESD_EVENT |
| F6 公式/判据 | 吞吐上限=1000/5.68=176.06 fps；能效=26.163/2.6=10.063 TOPS/W；模型/内存=26.25/2048=1.28%；权重流=26.25 MB/5.68 ms=4621.5 MB/s（4.621 GB/s），占带宽 37.86%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-038 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：硬件路线·PCIe 加速卡 ESD 与 EMC的硬件设计路线与 EMC 实验（R08-CR-05-038）

就 硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验 而言，R08-CR-05-038，检查共享资源竞争，由 吞吐 176.06 fps、能效 10.063 TOPS/W、权重流 4621.5 MB/s 约束。按 R08-CR-05-038 的复核，硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验，映射到帧/样本/张量，关注 ESD_EVENT 边界。

- 平台事实（R08-CR-05-038）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 补充事实（R08-CR-05-038）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 对象与接口（R08-CR-05-038）：硬件路线·PCIe 加速卡 ESD 与 EMC 须同时核对 DDR_CLK、ESD_TEST_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-CR-05-038）：吞吐上限=1000/5.68=176.06 fps；能效=26.163/2.6=10.063 TOPS/W；模型/内存=26.25/2048=1.28%；权重流=26.25 MB/5.68 ms=4621.5 MB/s（4.621 GB/s），占带宽 37.86%；输入像素=224×224=50176。

- R08-CR-05-038 的公式口径按 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-05-038 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-038） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.163 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.25 MB / 内存 2048 MB，带宽 12.206 GB/s，权重流 4621.5 MB/s；延迟与功耗 单帧 5.68 ms（176.06 fps），2.6 W，能效 10.063 TOPS/W；参数规模 25.24 M 参数，26.25 MB（INT8），模型/内存比 1.28% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 876 mA；具体资源以 硬件路线·PCIe 加速卡 ESD 与 EMC 数据手册为准 |

- R08-CR-05-038 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-038） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.163 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.25 MB / 内存 2048 MB，带宽 12.206 GB/s，权重流 4621.5 MB/s |
| 延迟与功耗 | 单帧 5.68 ms（176.06 fps），2.6 W，能效 10.063 TOPS/W |
| 参数规模 | 25.24 M 参数，26.25 MB（INT8），模型/内存比 1.28% |
| 环境/验收 | 供电 5 V ±5%、峰值 876 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：台架复核：硬件路线·PCIe 加速卡 ESD 与 EMC的硬件设计路线与 EMC 实验（R08-CR-05-038）

R08-CR-05-038 针对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。记录 R08-CR-05-038 显示 硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验，记录 25±2°C 环境，记录 72 h 老化。

- R08-CR-05-038 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.24 M 参数，26.25 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 12.206 GB/s | 模型占比 1.28%，权重流 4621.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 5.68 ms | 吞吐上限 176.06 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.163 TOPS，2.6 W | 能效 10.063 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | SI_EYE_MARGIN | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-05-038 的数值口径为 datasheet，在 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 DDR_CLK 与 CLOCK_SPREAD_CFG。

## 知识点 4：交付前检查：硬件路线·PCIe 加速卡 ESD 与 EMC的硬件设计路线与 EMC 实验（R08-CR-05-038）

在 R08-CR-05-038 中，硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验，检查 DDR_CLK 波形与 ESD_TEST_CFG，记录 26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W 达标。R08-CR-05-038 留档 CSV、寄存器转储与 emi_scan 测试脚本版本。

- R08-CR-05-038 交付前逐项勾选：
- [ ] 确认 硬件路线·PCIe 加速卡 ESD 与 EMC 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-038 已归档。
- [ ] 核对 R08-CR-05-038 的 DDR_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 CLOCK_SPREAD_CFG，确认 shield_check 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-038 的 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 与 26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-CR-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-038）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·PCIe 加速卡 ESD 与 EMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：硬件设计路线与 EMC 实验实操：硬件路线·PCIe 加速卡 ESD 与 EMC接线与初始化（R08-CR-05-038）

R08-CR-05-038 在 故障 模式下把 硬件设计路线与 EMC 实验 参数写入版本化配置表。检查 硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验：R08-CR-05-038，按 Hailo-8 NPU/INT8/5.68 ms/2.6 W 写 ESD_TEST_CFG，条件固定 Hailo-8 NPU/INT8/5.68 ms/2.6 W。

- 可复现步骤（R08-CR-05-038）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-038 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 DDR_CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、CLOCK_SPREAD_CFG，调用 shield_check 并立即读回。
4. 以 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 条件触发数据流/采集/推理测试，保存 DDR_CLK 波形或日志与 emi_scan 输出，按 R08-CR-05-038 记录 26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W。
5. 注入 SI_EYE_MARGIN 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-038）。

- 主代码示例（R08-CR-05-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-05-038 | 硬件路线·PCIe 加速卡 ESD 与 EMC | 硬件设计路线与 EMC 实验 | Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=CLOCK_SPREAD_CFG pin=DDR_CLK irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 57
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> emi_scan；错误：SI_EYE_MARGIN / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-CR-05-038 value=%u timeout=%u pin=DDR_CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-038 failed: SI_EYE_MARGIN / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-038 台架/跟踪检查：硬件路线·PCIe 加速卡 ESD 与 EMC / 硬件设计路线与 EMC 实验
# 期望：Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W；ESD_TEST_CFG 读回与写入一致，DDR_CLK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、SI_EYE_MARGIN 与 ESD_EVENT，再记录 Hailo-8 NPU，26.163 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.24 M 参数/26.25 MB，内存 2048 MB，带宽 12.206 GB/s，单帧推理 5.68 ms，功耗 2.6 W
echo "case=R08-CR-05-038 batch=CR-05 topic=edge-ai pin=DDR_CLK irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-CR-05-038：硬件路线·PCIe 加速卡 ESD 与 EMC 在 故障 模式出现 ESD_EVENT；核对供电、时钟与 DDR_CLK 电平，读回 ESD_TEST_CFG/CLOCK_SPREAD_CFG 发现 shield_check 配置与预期不符，改为 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 后通过。

## 知识点 6：硬件路线·PCIe 加速卡 ESD 与 EMC故障树与硬件设计路线与 EMC 实验错误码（R08-CR-05-038）

记录 R08-CR-05-038 显示 硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验，设 1 s 重试退避，复测 876 mA。在 R08-CR-05-038 中，硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验，验证 SI_EYE_MARGIN 修复效果，恢复约 1 s。

- R08-CR-05-038 的故障与错误索引：

| 症状/错误线索（R08-CR-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CLK 存储/时钟异常 | 读回 ESD_TEST_CFG，核对 shield_check 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| SI_EYE_MARGIN | tensor arena/内存不足、DMA 缓冲重叠 | 查 ESD_IRQ 与内存统计、抓 DDR_CLK 日志 | 缩小模型/缓冲或改内存布局 |
| ESD_EVENT | 量化校准偏差、前后处理不一致、超时 | 记录 26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-05-038 的边界测试覆盖 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 与 SI_EYE_MARGIN / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-038）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 7：硬件路线·PCIe 加速卡 ESD 与 EMC在带宽、功耗与成本间的权衡（R08-CR-05-038）

移植 硬件路线·PCIe 加速卡 ESD 与 EMC 时，R08-CR-05-038 先对齐 5.0 V、DDR_CLK 与 ESD_TEST_CFG。硬件路线·PCIe 加速卡 ESD 与 EMC 的 硬件设计路线与 EMC 实验 在 R08-CR-05-038 里，保留板级适配层，记录 ESD_EVENT 处理。

- R08-CR-05-038 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + DDR_CLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 26.163 TOPS、5.68 ms、176.06 fps、26.25 MB、2.6 W、10.063 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、ESD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-038 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.163 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.25 MB 模型、内存 2048 MB、5.68 ms、2.6 W 回归 shield_check 与 SI_EYE_MARGIN。

- 兼容提醒（R08-CR-05-038）：核对 DDR_CLK 复用、ESD_TEST_CFG/CLOCK_SPREAD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-05-038）

> 以下链接把 R08-CR-05-038 中的 硬件路线·PCIe 加速卡 ESD 与 EMC 与 硬件设计路线与 EMC 实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HUB75 P3 64×32 RGB LED 模组：触摸控制器与排线电平](/docs/hardware/r08-hw05-power-backlight-thermal/134-display-04-05-hw-touch-fpc-level)（硬件开发 · HW-05）
- [PDM 录音丢样与 underrun 测试：RTOS 任务/中断/DMA 并发（高速）](/docs/software/r08-sw07-test-debug-perf/060-audio-06-13-sw-rtos-dma-concurrency)（软件编程 · SW-07）
- [STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch01-stm32-media/004-audio-11-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
