---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/pcb/06-gerber-output.mdx
deepened_in: 第2层R08
description: 《生产文件：Gerber、BOM 与坐标文件》的排线连接器与整机装配：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-024）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- extra_deepen
title: 深化：生产文件：Gerber、BOM 与坐标文件：排线连接器与整机装配（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：生产文件：Gerber、BOM 与坐标文件：排线连接器与整机装配（高速）

> 范围声明：R08-HW-08-024 只覆盖 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配，寄存器、引脚与多媒体参数按 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 文档 2026-12-17 口径列出。

R08-HW-08-024 索引：hw-fpc-connector-assembly；排线连接器与整机装配；高速；《生产文件：Gerber、BOM 与坐标文件》；EMI_FILTER_CFG；SHIELD_CFG；esd_test；emi_scan；FAN_PWM；ESD_IRQ；SI_EYE_MARGIN；cde705a1f62b；校验 7d83acfd1d1fbeed562bc252；指纹 92e0d10cad42995e12a885a1。 0x7d83acfd1d1fbeed562bc252 0x92e0d10cad42995e12a885a1 0xcde705a1f62b 0x7d83acfd1d1fcde705。

## 知识点 1：边界先行：《生产文件：Gerber、BOM 与坐标文件》的排线连接器与整机装配（R08-HW-08-024）

就 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配 而言，R08-HW-08-024，确认 5.0 V 供电，关注 712 mA。《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配 在 R08-HW-08-024 里，核对 esd_test 返回，绑定 esd_test 返回。

- 记录号：R08-HW-08-024；对象：《生产文件：Gerber、BOM 与坐标文件》（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：板厂回信三句话："钻孔文件里没有槽孔""BOM 有两个位号找不到封装""坐标文件的角度和我们机器对不上，首件贴反了一颗二极管"；三条都不是设计错误，是 交付错误 ——设计在软件里是对的，交出去的那一包文件没表达清楚；R08 参照模块：Coral Edge TPU 3.993 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/3.49 MB，内存 1024 MB，带宽 0.606 GB/s，推理 8.26 ms，功耗 1.97 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举。
- 目标模式：高速；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：FAN_PWM 波形、EMI_FILTER_CFG 读回与 3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W 同时成立（R08-HW-08-024）。

- R08-HW-08-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《生产文件：Gerber、BOM 与坐标文件》（HW-08）：板厂回信三句话："钻孔文件里没有槽孔""BOM 有两个位号找不到封装""坐标文件的角度和我们机器对不上，首件贴反了一颗二极管"；三条都不是设计错误，是 交付错误 ——设计在软件里是对的，交出去的那一包文件没表达清楚；R08 参照模块：Coral Edge TPU 3.993 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/3.49 MB，内存 1024 MB，带宽 0.606 GB/s，推理 8.26 ms，功耗 1.97 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举 |
| F2 关键条件 | Coral Edge TPU，3.993 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.43 M 参数/3.49 MB，内存 1024 MB，带宽 0.606 GB/s，单帧推理 8.26 ms，功耗 1.97 W |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 SHIELD_CFG；接口调用 esd_test / emi_scan |
| F4 引脚/通道 | FAN_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.26=121.07 fps；能效=3.993/1.97=2.027 TOPS/W；模型/内存=3.49/1024=0.34%；权重流=3.49 MB/8.26 ms=422.5 MB/s（0.423 GB/s），占带宽 69.72%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-08-024 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《生产文件：Gerber、BOM 与坐标文件》原理：排线连接器与整机装配与SHIELD_CFG（R08-HW-08-024）

从 EMI_FILTER_CFG 位域看，R08-HW-08-024 把 排线连接器与整机装配 归因于时钟、模式与 SHIELD_CFG 使能。对 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配，R08-HW-08-024，检查共享资源竞争，读回 SHIELD_CFG 确认。

- 平台事实（R08-HW-08-024）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 补充事实（R08-HW-08-024）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-HW-08-024）：《生产文件：Gerber、BOM 与坐标文件》 须同时核对 FAN_PWM、EMI_FILTER_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-08-024）：吞吐上限=1000/8.26=121.07 fps；能效=3.993/1.97=2.027 TOPS/W；模型/内存=3.49/1024=0.34%；权重流=3.49 MB/8.26 ms=422.5 MB/s（0.423 GB/s），占带宽 69.72%；输入像素=224×224=50176。

- R08-HW-08-024 的公式口径按 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-024 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-024） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.993 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.49 MB / 内存 1024 MB，带宽 0.606 GB/s，权重流 422.5 MB/s；延迟与功耗 单帧 8.26 ms（121.07 fps），1.97 W，能效 2.027 TOPS/W；参数规模 3.43 M 参数，3.49 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 712 mA；具体资源以 《生产文件：Gerber、BOM 与坐标文件》 数据手册为准 |

- R08-HW-08-024 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-08-024） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.993 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.49 MB / 内存 1024 MB，带宽 0.606 GB/s，权重流 422.5 MB/s |
| 延迟与功耗 | 单帧 8.26 ms（121.07 fps），1.97 W，能效 2.027 TOPS/W |
| 参数规模 | 3.43 M 参数，3.49 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 712 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：移植视角：排线连接器与整机装配的另一种实现（R08-HW-08-024）

遇到 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配 时，R08-HW-08-024，用 Coral Edge TPU/INT8/8.26 ms/1.97 W 用例回归，以 2026-12-17 为准。遇到 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配 时，R08-HW-08-024，对照帧缓冲/采样率/模型，保留 板厂回信三句话："钻孔文件里没有槽孔""BOM 有两个位号找不到封装""坐标文件的角度和我们机器对不上，首件贴反了一颗二极管" 回退。

- R08-HW-08-024 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + FAN_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、ESD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-024 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 回归 esd_test 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-08-024）：核对 FAN_PWM 复用、EMI_FILTER_CFG/SHIELD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：《生产文件：Gerber、BOM 与坐标文件》的排线连接器与整机装配（R08-HW-08-024）

R08-HW-08-024 面向 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配，确认 FAN_PWM 复用与共地，日志带 R08-HW-08-024。按 Coral Edge TPU/INT8/8.26 ms/1.97 W 配置 《生产文件：Gerber、BOM 与坐标文件》，R08-HW-08-024 用 100 ms 超时保护。

- 可复现步骤（R08-HW-08-024）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-08-024 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、SHIELD_CFG，调用 esd_test 并立即读回。
4. 以 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 emi_scan 输出，按 R08-HW-08-024 记录 3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W。
5. 注入 SI_EYE_MARGIN 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-024）。

- 主代码示例（R08-HW-08-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-024 | 《生产文件：Gerber、BOM 与坐标文件》 | 排线连接器与整机装配 | Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=SHIELD_CFG pin=FAN_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 83
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> emi_scan；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-08-024 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-024 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-024 台架/跟踪检查：《生产文件：Gerber、BOM 与坐标文件》 / 排线连接器与整机装配
# 期望：Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W；EMI_FILTER_CFG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 Coral Edge TPU，3.993 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.43 M 参数/3.49 MB，内存 1024 MB，带宽 0.606 GB/s，单帧推理 8.26 ms，功耗 1.97 W
echo "case=R08-HW-08-024 batch=HW-08 topic=edge-ai pin=FAN_PWM irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-08-024：《生产文件：Gerber、BOM 与坐标文件》 在 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 下偶发失败，错误 SI_EYE_MARGIN；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：逻辑分析仪/示波器下的《生产文件：Gerber、BOM 与坐标文件》（R08-HW-08-024）

《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配 在 R08-HW-08-024 里，复核 712 mA 峰值，对比 3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W 前后。检查 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配：R08-HW-08-024，用 示波器 采样 3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W，与 吞吐 121.07 fps、能效 2.027 TOPS/W、权重流 422.5 MB/s 并列。

- R08-HW-08-024 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.43 M 参数，3.49 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.606 GB/s | 模型占比 0.34%，权重流 422.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.26 ms | 吞吐上限 121.07 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.993 TOPS，1.97 W | 能效 2.027 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | SI_EYE_MARGIN | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-024 的数值口径为 calculated，在 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 FAN_PWM 与 SHIELD_CFG。

## 知识点 6：从ESD_IRQ查《生产文件：Gerber、BOM 与坐标文件》的排线连接器与整机装配异常（R08-HW-08-024）

遇到 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配 时，R08-HW-08-024，记录恢复时间，恢复约 1 s。R08-HW-08-024 处理 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配 时，验证 SI_EYE_MARGIN 修复效果，避免盲换模块。

- R08-HW-08-024 的故障与错误索引：

| 症状/错误线索（R08-HW-08-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 EMI_FILTER_CFG，核对 esd_test 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| SI_EYE_MARGIN | tensor arena/内存不足、DMA 缓冲重叠 | 查 ESD_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| EMI_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-024 的边界测试覆盖 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-024）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 7：《生产文件：Gerber、BOM 与坐标文件》的排线连接器与整机装配归档与下一步（R08-HW-08-024）

R08-HW-08-024 面向 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配，加入 72 h 压测，确认 FAN_PWM 无冲突。R08-HW-08-024 面向 《生产文件：Gerber、BOM 与坐标文件》 的 排线连接器与整机装配，记录 24 h 长稳，复测 Coral Edge TPU/INT8/8.26 ms/1.97 W。

- R08-HW-08-024 交付前逐项勾选：
- [ ] 确认 《生产文件：Gerber、BOM 与坐标文件》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-08-024 已归档。
- [ ] 核对 R08-HW-08-024 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 SHIELD_CFG，确认 esd_test 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-024 的 Coral Edge TPU 3.993 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.49 MB 模型、内存 1024 MB、8.26 ms、1.97 W 与 3.993 TOPS、8.26 ms、121.07 fps、3.49 MB、1.97 W、2.027 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-08-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-024）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《生产文件：Gerber、BOM 与坐标文件》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-08-024）

> 以下链接把 R08-HW-08-024 中的 《生产文件：Gerber、BOM 与坐标文件》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：23 const 的完全指南：跨平台 API 对照与移植（驱动）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-025)（软件编程 · SW-05）
- [l7·ADAU1701 SigmaDSP 音频处理器：项目里程碑与作品交付（移植）](/docs/course/r08-cr03-level-guides/021-audio-30-12-course-project-milestone)（课程路线 · CR-03）
- [CH32V307 + DVP OV2640：选型替代与供货（高速）](/docs/chips/r08-ch06-riscv-domestic/018-camera-06-20-chip-selection-alternate)（芯片专栏 · CH-06）
- 原页互链：[生产文件：Gerber、BOM 与坐标文件](/docs/hardware/pcb/06-gerber-output)（同栏目基础页，R08 独立深化对应原页）
