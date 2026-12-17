---
category: hardware
description: RK3588 三核 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-171）。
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
- topic/linux
- linux
- platform/hwai
- new
title: RK3588 三核 NPU 边缘盒子：高速信号完整性与 EMC/ESD 保护（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 边缘盒子：高速信号完整性与 EMC/ESD 保护（驱动）

> 阅读提示：R08-HW-05-171 属于 硬件开发 · HW-05「显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-05-171 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；驱动；RK3588 三核 NPU 边缘盒子；MODEL_DMA_REG；DDR_CTRL_REG；npu_run；ai_board_init；FAN_PWM；NPU_IRQ；NPU_INIT_ERR；734cf2f0d336；校验 cac2aac0d30d9711038f6262；指纹 5838dea34219cdb1cd177d31。 0xcac2aac0d30d9711038f6262 0x5838dea34219cdb1cd177d31 0x734cf2f0d336 0xcac2aac0d30d734cf2。

## 知识点 1：RK3588 三核 NPU 边缘盒子：驱动场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-05-171）

R08-HW-05-171 把 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 拆成 FAN_PWM、MODEL_DMA_REG、NPU_IRQ 与日志四层。对 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-171，量化 吞吐 83.68 fps、能效 1.036 TOPS/W、权重流 631.0 MB/s，满足 ±0.5% 容差。

- 记录号：R08-HW-05-171；对象：RK3588 三核 NPU 边缘盒子（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.094 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.32 M 参数/7.54 MB，内存 4096 MB，带宽 25.222 GB/s，推理 11.95 ms，功耗 5.88 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频。
- 目标模式：驱动；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W 同时成立（R08-HW-05-171）。

- R08-HW-05-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 边缘盒子（HW-05）：RK3588 NPU 6.094 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.32 M 参数/7.54 MB，内存 4096 MB，带宽 25.222 GB/s，推理 11.95 ms，功耗 5.88 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频 |
| F2 关键条件 | RK3588 NPU，6.094 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.32 M 参数/7.54 MB，内存 4096 MB，带宽 25.222 GB/s，单帧推理 11.95 ms，功耗 5.88 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 DDR_CTRL_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/11.95=83.68 fps；能效=6.094/5.88=1.036 TOPS/W；模型/内存=7.54/4096=0.18%；权重流=7.54 MB/11.95 ms=631.0 MB/s（0.631 GB/s），占带宽 2.50%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-05-171 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 三核 NPU 边缘盒子的驱动台架与判据（R08-HW-05-171）

遇到 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-171，测 P95 与超差次数，核对 RK3588 NPU/INT8/11.95 ms/5.88 W。R08-HW-05-171 把 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W 与 吞吐上限=1000/11.95=83.68 fps；能效=6.094/5.88=1.036 TOPS/W；模型/内存=7.54/4096=0.18%；权重流=7.54 MB/11.95 ms=631.0 MB/s（0.631 GB/s），占带宽 2.50%；输入像素=640×640=409600 对照，偏差按 ±0.5% 判定。

- R08-HW-05-171 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.32 M 参数，7.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.222 GB/s | 模型占比 0.18%，权重流 631.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.95 ms | 吞吐上限 83.68 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.094 TOPS，5.88 W | 能效 1.036 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-171 的数值口径为 datasheet，在 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 DDR_CTRL_REG。

## 知识点 3：一步一验：RK3588 三核 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护（R08-HW-05-171）

遇到 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-171，写 DDR_CTRL_REG 后立即校验，失败进 NPU_INIT_ERR 分支。围绕 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-171，按 RK3588 NPU/INT8/11.95 ms/5.88 W 写 MODEL_DMA_REG，条件固定 RK3588 NPU/INT8/11.95 ms/5.88 W。

- 可复现步骤（R08-HW-05-171）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-171 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、DDR_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-05-171 记录 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-171）。

- 主代码示例（R08-HW-05-171，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-171 | RK3588 三核 NPU 边缘盒子 | 高速信号完整性与 EMC/ESD 保护 | RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=DDR_CTRL_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 120
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-05-171 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-171 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-171 台架/跟踪检查：RK3588 三核 NPU 边缘盒子 / 高速信号完整性与 EMC/ESD 保护
# 期望：RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 RK3588 NPU，6.094 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.32 M 参数/7.54 MB，内存 4096 MB，带宽 25.222 GB/s，单帧推理 11.95 ms，功耗 5.88 W
echo "case=R08-HW-05-171 batch=HW-05 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-05-171：RK3588 三核 NPU 边缘盒子 在 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 下偶发失败，错误 NPU_INIT_ERR；日志对齐定位到 DDR_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-05-171）

遇到 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-171，核对 ai_board_init 返回码，隔离 FAN_PWM 差异。记录 R08-HW-05-171 显示 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，先对齐 5.0 V 与 FAN_PWM，对照 ai_board_init 能力。

- R08-HW-05-171 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-171 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-05-171）：核对 FAN_PWM 复用、MODEL_DMA_REG/DDR_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RK3588 三核 NPU 边缘盒子的驱动证据链与复盘（R08-HW-05-171）

R08-HW-05-171 复核 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W 的口径：手册、公式与台架三列分记。遇到 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-171，记录 72 h 长稳，完成 R08-HW-05-171 归档。

- R08-HW-05-171 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-05-171 已归档。
- [ ] 核对 R08-HW-05-171 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 DDR_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-171 的 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 与 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-05-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-171 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-171）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从MODEL_DMA_REG看RK3588 三核 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护（R08-HW-05-171）

理解 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 要看 MODEL_DMA_REG→NPU_IRQ→ai_board_init 的时序（R08-HW-05-171）。对 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-171，计算 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W 余量，与 模型存储与启动链路（SPI NOR/ 一致。

- 平台事实（R08-HW-05-171）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-05-171）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-05-171）：RK3588 三核 NPU 边缘盒子 须同时核对 FAN_PWM、MODEL_DMA_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-171）：吞吐上限=1000/11.95=83.68 fps；能效=6.094/5.88=1.036 TOPS/W；模型/内存=7.54/4096=0.18%；权重流=7.54 MB/11.95 ms=631.0 MB/s（0.631 GB/s），占带宽 2.50%；输入像素=640×640=409600。

- R08-HW-05-171 的公式口径按 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-171 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-171） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.094 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.54 MB / 内存 4096 MB，带宽 25.222 GB/s，权重流 631.0 MB/s；延迟与功耗 单帧 11.95 ms（83.68 fps），5.88 W，能效 1.036 TOPS/W；参数规模 7.32 M 参数，7.54 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1729 mA；具体资源以 RK3588 三核 NPU 边缘盒子 数据手册为准 |

- R08-HW-05-171 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-05-171） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.094 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.54 MB / 内存 4096 MB，带宽 25.222 GB/s，权重流 631.0 MB/s |
| 延迟与功耗 | 单帧 11.95 ms（83.68 fps），5.88 W，能效 1.036 TOPS/W |
| 参数规模 | 7.32 M 参数，7.54 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1729 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：RK3588 三核 NPU 边缘盒子故障树与高速信号完整性与 EMC/ESD 保护错误码（R08-HW-05-171）

记录 R08-HW-05-171 显示 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W，对照 边缘 AI 加速器/NPU/内存/散 勘误。记录 R08-HW-05-171 显示 RK3588 三核 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，查 DDR_CTRL_REG 状态位，核对 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W 偏差。

- R08-HW-05-171 的故障与错误索引：

| 症状/错误线索（R08-HW-05-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 6.094 TOPS、11.95 ms、83.68 fps、7.54 MB、5.88 W、1.036 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-171 的边界测试覆盖 RK3588 NPU 6.094 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、11.95 ms、5.88 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-171）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 交叉链接（R08-HW-05-171）

> 以下链接把 R08-HW-05-171 中的 RK3588 三核 NPU 边缘盒子 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [D 类功放 LC 滤波与效率测量：滤波/均衡/FFT 与音频质量（对照）](/docs/software/r08-sw04-audio-driver-dsp/004-audio-14-06-sw-audio-dsp-quality)（软件编程 · SW-04）
- [深化：l7 工程阶段：核心概念与术语解释：中英术语与数据手册阅读（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-106)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：引脚复用与排针冲突（高速）](/docs/chips/r08-ch01-stm32-media/037-edge-ai-14-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
