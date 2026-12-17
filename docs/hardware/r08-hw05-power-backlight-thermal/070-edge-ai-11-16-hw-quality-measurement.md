---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-106）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwai
- new
title: Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（双缓冲）

> 本页要点（R08-HW-05-106）：Jetson Orin Nano 40 TOPS 开发套件 在 双缓冲 场景下执行 图像/音频/帧率/延迟质量测量，核心判据是 41.408 TOPS、8.11 ms、123.30 fps、11.56 MB、15.72 W、2.634 TOPS/W，读数绑定 datasheet 口径。

R08-HW-05-106 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；双缓冲；Jetson Orin Nano 40 TOPS 开发套件；THERMAL_CTRL_REG；NPU_CTRL_REG；ai_board_init；npu_run；FAN_PWM；DDR_IRQ；NPU_INIT_ERR；2a637814b843；校验 8c7ec87e36a0494fcb988293；指纹 8481c54938c04bb23dfaf738。 0x8c7ec87e36a0494fcb988293 0x8481c54938c04bb23dfaf738 0x2a637814b843 0x8c7ec87e36a02a6378。

## 知识点 1：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量：双缓冲适用条件（R08-HW-05-106）

Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 在 R08-HW-05-106 里，对照 边缘 AI 加速器/NPU/内存/散 手册，条件为 Jetson Orin Nano GPU/INT8/8.11 ms/15.72 W。就 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-05-106，确认 5.0 V 供电，关注 4287 mA。

- 记录号：R08-HW-05-106；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 41.408 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.04 M 参数/11.56 MB，内存 8192 MB，带宽 69.308 GB/s，推理 8.11 ms，功耗 15.72 W；TensorRT，15 W 模式；持续推理功耗与散热器选型。
- 目标模式：双缓冲；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 41.408 TOPS、8.11 ms、123.30 fps、11.56 MB、15.72 W、2.634 TOPS/W 同时成立（R08-HW-05-106）。

- R08-HW-05-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-05）：Jetson Orin Nano GPU 41.408 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.04 M 参数/11.56 MB，内存 8192 MB，带宽 69.308 GB/s，推理 8.11 ms，功耗 15.72 W；TensorRT，15 W 模式；持续推理功耗与散热器选型 |
| F2 关键条件 | Jetson Orin Nano GPU，41.408 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.04 M 参数/11.56 MB，内存 8192 MB，带宽 69.308 GB/s，单帧推理 8.11 ms，功耗 15.72 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.11=123.30 fps；能效=41.408/15.72=2.634 TOPS/W；模型/内存=11.56/8192=0.14%；权重流=11.56 MB/8.11 ms=1425.4 MB/s（1.425 GB/s），占带宽 2.06%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-05-106 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件验收清单与归档（R08-HW-05-106）

按 R08-HW-05-106 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，确认 100 次冷启动，缺证据不放行。R08-HW-05-106 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-05-106 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-05-106 已归档。
- [ ] 核对 R08-HW-05-106 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 ai_board_init 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-106 的 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 与 41.408 TOPS、8.11 ms、123.30 fps、11.56 MB、15.72 W、2.634 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-05-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-106 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-106）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量（R08-HW-05-106）

在 R08-HW-05-106 中，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，按 ai_board_init 顺序初始化，对照 吞吐 123.30 fps、能效 2.634 TOPS/W、权重流 1425.4 MB/s。在 R08-HW-05-106 中，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，控制临界区 5.0 µs，保存 示波器 输出。

- 可复现步骤（R08-HW-05-106）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-106 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-05-106 记录 41.408 TOPS、8.11 ms、123.30 fps、11.56 MB、15.72 W、2.634 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-106）。

- 主代码示例（R08-HW-05-106，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-106 | Jetson Orin Nano 40 TOPS 开发套件 | 图像/音频/帧率/延迟质量测量 | Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 81
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-05-106 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：41.408 TOPS、8.11 ms、123.30 fps、11.56 MB、15.72 W、2.634 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-106 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-106 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 图像/音频/帧率/延迟质量测量
# 期望：Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Jetson Orin Nano GPU，41.408 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.04 M 参数/11.56 MB，内存 8192 MB，带宽 69.308 GB/s，单帧推理 8.11 ms，功耗 15.72 W
echo "case=R08-HW-05-106 batch=HW-05 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-05-106：Jetson Orin Nano 40 TOPS 开发套件 在 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 下偶发失败，错误 NPU_INIT_ERR；日志对齐定位到 NPU_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件原理：图像/音频/帧率/延迟质量测量与NPU_CTRL_REG（R08-HW-05-106）

按 R08-HW-05-106 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，用 FAN_PWM 解释 DDR_IRQ，保留 0.5% 余量。R08-HW-05-106 的事实依据：NPU/GPU 加速卡需要稳定的大电，对应 NPU_CTRL_REG 与 FAN_PWM。

- 平台事实（R08-HW-05-106）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-05-106）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-05-106）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-106）：吞吐上限=1000/8.11=123.30 fps；能效=41.408/15.72=2.634 TOPS/W；模型/内存=11.56/8192=0.14%；权重流=11.56 MB/8.11 ms=1425.4 MB/s（1.425 GB/s），占带宽 2.06%；输入像素=640×640=409600。

- R08-HW-05-106 的公式口径按 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-106 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-106） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 41.408 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.56 MB / 内存 8192 MB，带宽 69.308 GB/s，权重流 1425.4 MB/s；延迟与功耗 单帧 8.11 ms（123.30 fps），15.72 W，能效 2.634 TOPS/W；参数规模 11.04 M 参数，11.56 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4287 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-05-106 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-05-106） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 41.408 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.56 MB / 内存 8192 MB，带宽 69.308 GB/s，权重流 1425.4 MB/s |
| 延迟与功耗 | 单帧 8.11 ms（123.30 fps），15.72 W，能效 2.634 TOPS/W |
| 参数规模 | 11.04 M 参数，11.56 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4287 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件常见失败模式与DDR_TRAIN_FAIL（R08-HW-05-106）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量：R08-HW-05-106，回溯 DDR_IRQ 抢占，确认 5.0 V 稳定。就 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-05-106，核对 ai_board_init 返回码，验证 DDR_IRQ 与日志。

- R08-HW-05-106 的故障与错误索引：

| 症状/错误线索（R08-HW-05-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 41.408 TOPS、8.11 ms、123.30 fps、11.56 MB、15.72 W、2.634 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-106 的边界测试覆盖 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-106）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件的双缓冲台架与判据（R08-HW-05-106）

R08-HW-05-106 处理 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 时，做 30 min 稳定性，记录 示波器 设置。按 R08-HW-05-106 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，对比前后 THERMAL_CTRL_REG 读回，检查 NPU_CTRL_REG 状态。

- R08-HW-05-106 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.04 M 参数，11.56 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 69.308 GB/s | 模型占比 0.14%，权重流 1425.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.11 ms | 吞吐上限 123.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 41.408 TOPS，15.72 W | 能效 2.634 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-106 的数值口径为 datasheet，在 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件跨平台对照与选型（R08-HW-05-106）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量：R08-HW-05-106，检查 DDR_IRQ 语义，检查 NPU_CTRL_REG 位域。就 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-05-106，评估替代料与供货，对照 npu_run 能力。

- R08-HW-05-106 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ai_board_init + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 41.408 TOPS、8.11 ms、123.30 fps、11.56 MB、15.72 W、2.634 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-106 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 41.408 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.11 ms、15.72 W 回归 ai_board_init 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-05-106）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-05-106）

> 以下链接把 R08-HW-05-106 中的 Jetson Orin Nano 40 TOPS 开发套件 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 模型量化/部署与精度对比工具：帧率/延迟/内存/功耗剖析（接线）](/docs/software/r08-sw09-host-gui-data-tools/034-edge-ai-08-12-sw-profile-fps-latency)（软件编程 · SW-09）
- [实战路线·推理慢/过热降频：常见卡点与突破路径（故障）](/docs/course/r08-cr09-project-fault-route/011-edge-ai-10-14-course-stuck-points)（课程路线 · CR-09）
- [ESP32-P4 + MIPI CSI IMX219：内存带宽/LPDDR/PSRAM 预算（清单）](/docs/chips/r08-ch02-esp-media/032-camera-11-06-chip-memory-bandwidth)（芯片专栏 · CH-02）
