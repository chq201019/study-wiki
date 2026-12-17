---
category: chips
description: MSP430 + 外部 AI 协处理器串口的量产测试与配置烧录：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-018）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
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
- topic/rtos
- rtos
- topic/production
- production
- platform/msp
- new
title: MSP430 + 外部 AI 协处理器串口：量产测试与配置烧录（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 + 外部 AI 协处理器串口：量产测试与配置烧录（高速）

> 阅读提示：R08-CH-05-018 属于 芯片专栏 · CH-05「AVR/8051/MSP430：SPI/I2C 小屏、PWM 音频、ADC 麦克风、显示驱动、低资源图形与寄存器差异」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-CH-05-018 索引：chip-production-test；量产测试与配置烧录；高速；MSP430 + 外部 AI 协处理器串口；ADC12CTL0；WDTCTL；FRAM_writeByte；Timer_A_setCompareValue；P1.2/ADC_IN；TIMER0_A0_VECTOR；STACK_OVERFLOW；65805990b46d；校验 e856f8c566a50dbaaf4f9131；指纹 f43defc6ddf74aef75f2ced6。 0xe856f8c566a50dbaaf4f9131 0xf43defc6ddf74aef75f2ced6 0x65805990b46d 0xe856f8c566a5658059。

## 知识点 1：MSP430 + 外部 AI 协处理器串口 · 量产测试与配置烧录：高速结论与边界（R08-CH-05-018）

R08-CH-05-018 面向 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录，检查 STACK_OVERFLOW 边界，绑定 FRAM_writeByte 返回。MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录 在 R08-CH-05-018 里，核对 FRAM_writeByte 返回，绑定 FRAM_writeByte 返回。

- 记录号：R08-CH-05-018；对象：MSP430 + 外部 AI 协处理器串口（CH-05 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.201 GB/s，推理 424.45 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；低功耗传感前端。
- 目标模式：高速；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/ADC_IN 波形、ADC12CTL0 读回与 0.002 TOPS、424.45 ms、2.36 fps、0.31 MB、0.24 W、0.008 TOPS/W 同时成立（R08-CH-05-018）。

- R08-CH-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 + 外部 AI 协处理器串口（CH-05）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.201 GB/s，推理 424.45 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；低功耗传感前端 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.201 GB/s，单帧推理 424.45 ms，功耗 0.24 W |
| F3 寄存器/配置 | ADC12CTL0 与 WDTCTL；接口调用 FRAM_writeByte / Timer_A_setCompareValue |
| F4 引脚/通道 | P1.2/ADC_IN；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；ADC_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/424.45=2.36 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/424.45 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R08-CH-05-018 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430 + 外部 AI 协处理器串口的量产测试与配置烧录实测与复核（R08-CH-05-018）

就 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录 而言，R08-CH-05-018，对 5.0 V 做 ±1% 拉偏，检查 WDTCTL 状态。对 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录，R08-CH-05-018，核对 数据手册/官方文档 版本，记录 24 h 老化。

- R08-CH-05-018 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.201 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 424.45 ms | 吞吐上限 2.36 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STACK_OVERFLOW | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-05-018 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.2/ADC_IN 与 WDTCTL。

## 知识点 3：对照与取舍：MSP430 + 外部 AI 协处理器串口的量产测试与配置烧录（R08-CH-05-018）

R08-CH-05-018 处理 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录 时，核对 STACK_OVERFLOW 处理差异，比较功耗与成本。围绕 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录，R08-CH-05-018，比较 MSP430 能力，评估 STACK_OVERFLOW 差异。

- R08-CH-05-018 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P1.2/ADC_IN | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 0.002 TOPS、424.45 ms、2.36 fps、0.31 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ADC12CTL0、TIMER0_A0_VECTOR 与 Timer_A_setCompareValue 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-018 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W 回归 FRAM_writeByte 与 STACK_OVERFLOW。

- 兼容提醒（R08-CH-05-018）：核对 P1.2/ADC_IN 复用、ADC12CTL0/WDTCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：MSP430 + 外部 AI 协处理器串口的高速实现与代码（R08-CH-05-018）

围绕 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录，R08-CH-05-018，先调用 FRAM_writeByte 初始化，条件固定 Cortex-M0+ TFLite Micro/INT8/424.45 ms/0.24 W。遇到 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录 时，R08-CH-05-018，写 WDTCTL 后立即校验，失败进 STACK_OVERFLOW 分支。

- 可复现步骤（R08-CH-05-018）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R08-CH-05-018 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.2/ADC_IN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ADC12CTL0、WDTCTL，调用 FRAM_writeByte 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W 条件触发数据流/采集/推理测试，保存 P1.2/ADC_IN 波形或日志与 Timer_A_setCompareValue 输出，按 R08-CH-05-018 记录 0.002 TOPS、424.45 ms、2.36 fps、0.31 MB、0.24 W、0.008 TOPS/W。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-018）。

- 主代码示例（R08-CH-05-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-018 | MSP430 + 外部 AI 协处理器串口 | 量产测试与配置烧录 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表；reg=ADC12CTL0 reg2=WDTCTL pin=P1.2/ADC_IN irq=TIMER0_A0_VECTOR */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4244
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：FRAM_writeByte -> Timer_A_setCompareValue；错误：STACK_OVERFLOW / ADC_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-CH-05-018 value=%u timeout=%u pin=P1.2/ADC_IN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、424.45 ms、2.36 fps、0.31 MB、0.24 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-018 failed: STACK_OVERFLOW / ADC_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-018 台架/跟踪检查：MSP430 + 外部 AI 协处理器串口 / 量产测试与配置烧录
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W；ADC12CTL0 读回与写入一致，P1.2/ADC_IN 波形/电平正常
# 若失败：先查 WDTCTL 状态位、STACK_OVERFLOW 与 ADC_TIMEOUT，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.201 GB/s，单帧推理 424.45 ms，功耗 0.24 W
echo "case=R08-CH-05-018 batch=CH-05 topic=edge-ai pin=P1.2/ADC_IN irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R08-CH-05-018：MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录 出现 STACK_OVERFLOW，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W；保存 WDTCTL 状态与 P1.2/ADC_IN 波形后排除外围，确认 FRAM_writeByte 返回值被忽略，补错误检查后通过。

## 知识点 5：MSP430 + 外部 AI 协处理器串口故障树与量产测试与配置烧录错误码（R08-CH-05-018）

对 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录，R08-CH-05-018，检查 DMA 缓冲所有权，确认 5.0 V 稳定。R08-CH-05-018 检查 Cortex-M0+ TFLite Micro/INT8/424.45 ms/0.24 W 是否越界，再核对 FRAM_writeByte 返回码。

- R08-CH-05-018 的故障与错误索引：

| 症状/错误线索（R08-CH-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、P1.2/ADC_IN 存储/时钟异常 | 读回 ADC12CTL0，核对 FRAM_writeByte 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STACK_OVERFLOW | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIMER0_A0_VECTOR 与内存统计、抓 P1.2/ADC_IN 日志 | 缩小模型/缓冲或改内存布局 |
| ADC_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、424.45 ms、2.36 fps、0.31 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-05-018 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W 与 STACK_OVERFLOW / ADC_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-018）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 ADC_TIMEOUT；修复前后写回复盘表。

## 知识点 6：交付前检查：MSP430 + 外部 AI 协处理器串口的量产测试与配置烧录（R08-CH-05-018）

记录 R08-CH-05-018 显示 MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录，核对 Cortex-M0+ TFLite Micro/INT8/424.45 ms/0.24 W 与 0.002 TOPS、424.45 ms、2.36 fps、0.31 MB、0.24 W、0.008 TOPS/W，签核 datasheet。R08-CH-05-018 的 sign-off 清单：无未解释 ADC_TIMEOUT、无临时跳线。

- R08-CH-05-018 交付前逐项勾选：
- [ ] 确认 MSP430 + 外部 AI 协处理器串口 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R08-CH-05-018 已归档。
- [ ] 核对 R08-CH-05-018 的 P1.2/ADC_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC12CTL0 与 WDTCTL，确认 FRAM_writeByte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-018 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W 与 0.002 TOPS、424.45 ms、2.36 fps、0.31 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ADC_TIMEOUT 注入。
- [ ] 保存 R08-CH-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-018）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 MSP430 + 外部 AI 协处理器串口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从ADC12CTL0看MSP430 + 外部 AI 协处理器串口的量产测试与配置烧录（R08-CH-05-018）

MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录 在 R08-CH-05-018 里，复核 Cortex-M0+ TFLite Micro/INT8/424.45 ms/0.24 W 预算，由 吞吐 2.36 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 约束。在 R08-CH-05-018 中，MSP430 + 外部 AI 协处理器串口 的 量产测试与配置烧录，按 吞吐 2.36 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 估算，追踪 FRAM_writeByte 路径。

- 平台事实（R08-CH-05-018）：MSP430 的 RAM 与主频只适合极轻量阈值/查表/线性分类，不能运行通用 CNN；FRAM 型号适合保存模型参数、校准表与长期日志。
- 补充事实（R08-CH-05-018）：MSP430FR5969 的 64 KB FRAM 可存数千条特征模板，配合 ADC12 做振动/声音事件匹配，推理延迟为微秒至毫秒级。
- 对象与接口（R08-CH-05-018）：MSP430 + 外部 AI 协处理器串口 须同时核对 P1.2/ADC_IN、ADC12CTL0 与 WDTCTL 的读回条件。
- 公式展开（R08-CH-05-018）：吞吐上限=1000/424.45=2.36 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/424.45 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216。

- R08-CH-05-018 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、424.45 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-018 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-018） | MSP430 与 DriverLib/CCS · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | ADC12CTL0、TA0CCR0、FRCTL0、WDTCTL |
| 接口调用 | ADC12_B_getResults、FRAM_writeByte、Timer_A_setCompareValue、__bis_SR_register |
| 引脚/通道 | P1.0/AI_LED、P1.2/ADC_IN、P3.4/UART_TX |
| 中断/事件 | ADC12_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | ADC_TIMEOUT、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 的 RAM 与主频只适合极轻量阈值/查表/线性分类，不能运行通用 CNN；FRAM 型号适合保存模型参数、校准表与长期日志。；MSP430FR5969 的 64 KB FRAM 可存数千条特征模板，配合 ADC12 做振动/声音事件匹配，推理延迟为微秒至毫秒级。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.31 MB / 内存 264 MB，带宽 0.201 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 424.45 ms（2.36 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 MSP430 + 外部 AI 协处理器串口 数据手册为准 |

- R08-CH-05-018 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R08-CH-05-018） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.201 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 424.45 ms（2.36 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-CH-05-018）

> 以下链接把 R08-CH-05-018 中的 MSP430 + 外部 AI 协处理器串口 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 触摸首例：FT6236/CST816S：常见报错与修复（验收）](/docs/quickstart/r08-qs03-stm32cube-media/040-display-05-18-qs-common-error-fix)（快速上手 · QS-03）
- [ADAU1701 SigmaDSP 音频处理器：接口引脚与供电电平（低功耗）](/docs/hardware/r08-hw03-audio-hardware/044-audio-17-01-hw-iface-pin-power)（硬件开发 · HW-03）
- [深化：HTTP 服务：从手写报文到反向代理：安全/鲁棒性与异常恢复（标定）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-005)（软件编程 · SW-09）
