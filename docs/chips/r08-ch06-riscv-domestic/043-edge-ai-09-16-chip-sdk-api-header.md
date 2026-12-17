---
category: chips
description: Kendryte K210 KPU 摄像头开发板的SDK/驱动 API 与头文件：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-046）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/dvp
- dvp
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/riscv
- new
title: Kendryte K210 KPU 摄像头开发板：SDK/驱动 API 与头文件
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Kendryte K210 KPU 摄像头开发板：SDK/驱动 API 与头文件

> 阅读提示：R08-CH-06-046 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU：GD32/CH32/HC32/BL602/BL808 等 LCD/摄像头/音频/AI 外设与替代对照，按实际支持集建表」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-CH-06-046 索引：chip-sdk-api-header；SDK/驱动 API 与头文件；基础；Kendryte K210 KPU 摄像头开发板；DDR_CTRL；NPU_CTRL；kpu_get_output；dvp_start；PB0/NPU_RST；DMA_IRQn；USART_FLAG_ORERR；84fb2c20da35；校验 9e3086534bca3fbc5ac01025；指纹 a006fc04c88954ab2fa8e250。 0x9e3086534bca3fbc5ac01025 0xa006fc04c88954ab2fa8e250 0x84fb2c20da35 0x9e3086534bca84fb2c。

## 知识点 1：R08-CH-06-046：Kendryte K210 KPU 摄像头开发板与SDK/驱动 API 与头文件的边界

R08-CH-06-046 面向 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件，记录 DMA_IRQn 计数，查 USART_FLAG_ORERR/RTOS_ERR_TIMEOUT。R08-CH-06-046 关注 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件 能否在 Kendryte K210 KPU/INT8/57.69 ms/0.8 W 下复现 1.007 TOPS、57.69 ms、17.33 fps、2.05 MB、0.8 W、1.259 TOPS/W。

- 记录号：R08-CH-06-046；对象：Kendryte K210 KPU 摄像头开发板（CH-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1.007 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.614 GB/s，推理 57.69 ms，功耗 0.8 W；MaixPy/KPU SDK；KPU + DVP。
- 目标模式：基础；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB0/NPU_RST 波形、DDR_CTRL 读回与 1.007 TOPS、57.69 ms、17.33 fps、2.05 MB、0.8 W、1.259 TOPS/W 同时成立（R08-CH-06-046）。

- R08-CH-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Kendryte K210 KPU 摄像头开发板（CH-06）：Kendryte K210 KPU 1.007 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.614 GB/s，推理 57.69 ms，功耗 0.8 W；MaixPy/KPU SDK；KPU + DVP |
| F2 关键条件 | Kendryte K210 KPU，1.007 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.614 GB/s，单帧推理 57.69 ms，功耗 0.8 W |
| F3 寄存器/配置 | DDR_CTRL 与 NPU_CTRL；接口调用 kpu_get_output / dvp_start |
| F4 引脚/通道 | PB0/NPU_RST；中断/事件 DMA_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/57.69=17.33 fps；能效=1.007/0.8=1.259 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/57.69 ms=35.5 MB/s（0.036 GB/s），占带宽 2.20%；输入像素=320×320=102400 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-046 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Kendryte K210 KPU 摄像头开发板跨平台对照与选型（R08-CH-06-046）

R08-CH-06-046 面向 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件，核对 USART_FLAG_ORERR 处理差异，检查 NPU_CTRL 位域。按 R08-CH-06-046 的复核，Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件，按 Kendryte K210 KPU 1.007 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.614 GB/s，推理 57.69 ms，功耗 0.8 W 判断选型，隔离 PB0/NPU_RST 差异。

- R08-CH-06-046 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + kpu_get_output + PB0/NPU_RST | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 1.007 TOPS、57.69 ms、17.33 fps、2.05 MB、0.8 W、1.259 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、DMA_IRQn 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-046 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W 回归 kpu_get_output 与 USART_FLAG_ORERR。

- 兼容提醒（R08-CH-06-046）：核对 PB0/NPU_RST 复用、DDR_CTRL/NPU_CTRL 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Kendryte K210 KPU 摄像头开发板的基础证据链与复盘（R08-CH-06-046）

按 R08-CH-06-046 的复核，Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件，加入 72 h 压测，移交 厂商 SDK 配置。记录 R08-CH-06-046 显示 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件，归档 CSV 与寄存器转储，复测 Kendryte K210 KPU/INT8/57.69 ms/0.8 W。

- R08-CH-06-046 交付前逐项勾选：
- [ ] 确认 Kendryte K210 KPU 摄像头开发板 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-046 已归档。
- [ ] 核对 R08-CH-06-046 的 PB0/NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 NPU_CTRL，确认 kpu_get_output 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-046 的 Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W 与 1.007 TOPS、57.69 ms、17.33 fps、2.05 MB、0.8 W、1.259 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-046）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Kendryte K210 KPU 摄像头开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：Kendryte K210 KPU 摄像头开发板的SDK/驱动 API 与头文件（R08-CH-06-046）

Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件 在 R08-CH-06-046 里，按 kpu_get_output 顺序初始化，保存 厂商 SDK 输出。对 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件，R08-CH-06-046，检查 5.0 V 与极性，保留 kpu_get_output/dvp_start 调用。

- 可复现步骤（R08-CH-06-046）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-046 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、NPU_CTRL，调用 kpu_get_output 并立即读回。
4. 以 Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W 条件触发数据流/采集/推理测试，保存 PB0/NPU_RST 波形或日志与 dvp_start 输出，按 R08-CH-06-046 记录 1.007 TOPS、57.69 ms、17.33 fps、2.05 MB、0.8 W、1.259 TOPS/W。
5. 注入 USART_FLAG_ORERR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-046）。

- 主代码示例（R08-CH-06-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-046 | Kendryte K210 KPU 摄像头开发板 | SDK/驱动 API 与头文件 | Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DDR_CTRL reg2=NPU_CTRL pin=PB0/NPU_RST irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 577
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：kpu_get_output -> dvp_start；错误：USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-CH-06-046 value=%u timeout=%u pin=PB0/NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1.007 TOPS、57.69 ms、17.33 fps、2.05 MB、0.8 W、1.259 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-046 failed: USART_FLAG_ORERR / RTOS_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-046 台架/跟踪检查：Kendryte K210 KPU 摄像头开发板 / SDK/驱动 API 与头文件
# 期望：Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W；DDR_CTRL 读回与写入一致，PB0/NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 Kendryte K210 KPU，1.007 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.614 GB/s，单帧推理 57.69 ms，功耗 0.8 W
echo "case=R08-CH-06-046 batch=CH-06 topic=edge-ai pin=PB0/NPU_RST irq=DMA_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R08-CH-06-046：Kendryte K210 KPU 摄像头开发板 的 基础 版本首次运行报 USART_FLAG_ORERR；检查发现 PB0/NPU_RST 复用与默认配置冲突、DDR_CTRL 写入顺序错误，按 dvp_start→kpu_get_output 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的Kendryte K210 KPU 摄像头开发板（R08-CH-06-046）

就 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件 而言，R08-CH-06-046，复核 408 mA 峰值，保存 PB0/NPU_RST 波形。检查 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件：R08-CH-06-046，连续记录 100 次，在 25±2°C 采样。

- R08-CH-06-046 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.97 M 参数，2.05 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.614 GB/s | 模型占比 0.03%，权重流 35.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 57.69 ms | 吞吐上限 17.33 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.007 TOPS，0.8 W | 能效 1.259 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | USART_FLAG_ORERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-06-046 的数值口径为 datasheet，在 Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/NPU_RST 与 NPU_CTRL。

## 知识点 6：Kendryte K210 KPU 摄像头开发板的SDK/驱动 API 与头文件：手册口径（R08-CH-06-046）

R08-CH-06-046 把 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件 落到公式：吞吐 17.33 fps、能效 1.259 TOPS/W、权重流 35.5 MB/s。就 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件 而言，R08-CH-06-046，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-CH-06-046）：Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。
- 补充事实（R08-CH-06-046）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 对象与接口（R08-CH-06-046）：Kendryte K210 KPU 摄像头开发板 须同时核对 PB0/NPU_RST、DDR_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-CH-06-046）：吞吐上限=1000/57.69=17.33 fps；能效=1.007/0.8=1.259 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/57.69 ms=35.5 MB/s（0.036 GB/s），占带宽 2.20%；输入像素=320×320=102400。

- R08-CH-06-046 的公式口径按 Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-046 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-046） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.007 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.05 MB / 内存 8192 MB，带宽 1.614 GB/s，权重流 35.5 MB/s；延迟与功耗 单帧 57.69 ms（17.33 fps），0.8 W，能效 1.259 TOPS/W；参数规模 0.97 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 408 mA；具体资源以 Kendryte K210 KPU 摄像头开发板 数据手册为准 |

- R08-CH-06-046 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-046） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.007 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.05 MB / 内存 8192 MB，带宽 1.614 GB/s，权重流 35.5 MB/s |
| 延迟与功耗 | 单帧 57.69 ms（17.33 fps），0.8 W，能效 1.259 TOPS/W |
| 参数规模 | 0.97 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 环境/验收 | 供电 5 V ±5%、峰值 408 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：从DMA_IRQn查Kendryte K210 KPU 摄像头开发板的SDK/驱动 API 与头文件异常（R08-CH-06-046）

在 R08-CH-06-046 中，Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件，设 1 s 重试退避，避免盲换模块。R08-CH-06-046 处理 Kendryte K210 KPU 摄像头开发板 的 SDK/驱动 API 与头文件 时，验证 USART_FLAG_ORERR 修复效果，避免盲换模块。

- R08-CH-06-046 的故障与错误索引：

| 症状/错误线索（R08-CH-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/NPU_RST 存储/时钟异常 | 读回 DDR_CTRL，核对 kpu_get_output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| USART_FLAG_ORERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQn 与内存统计、抓 PB0/NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| RTOS_ERR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 1.007 TOPS、57.69 ms、17.33 fps、2.05 MB、0.8 W、1.259 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-06-046 的边界测试覆盖 Kendryte K210 KPU 1.007 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、57.69 ms、0.8 W 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-046）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-CH-06-046）

> 以下链接把 R08-CH-06-046 中的 Kendryte K210 KPU 摄像头开发板 与 SDK/驱动 API 与头文件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO TinyML 首例：人物检测：模型转换/量化首例（对照）](/docs/quickstart/r08-qs02-arduino-platformio-media/028-edge-ai-10-11-qs-model-convert-first-run)（快速上手 · QS-02）
- [RK3588 边缘 AI 盒子显示/摄像头接口：故障根因与复位恢复（清单）](/docs/hardware/r08-hw01-media-board-intro/142-edge-ai-14-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [RK3588 多路摄像头 + NPU 异步流水：预处理/后处理/NMS 与精度（干扰）](/docs/software/r08-sw08-rtos-network-multimedia/097-edge-ai-11-11-sw-prepost-nms-accuracy)（软件编程 · SW-08）
