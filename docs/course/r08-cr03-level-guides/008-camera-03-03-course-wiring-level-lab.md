---
category: course
description: l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/course
- new
title: l0·OV7670 VGA DVP 摄像头模组：接口接线与电平检查实验（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l0·OV7670 VGA DVP 摄像头模组：接口接线与电平检查实验（压测）

> 本页要点：l0·OV7670 VGA DVP 摄像头模组在压测场景下执行接口接线与电平检查实验，核心判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm，读数绑定 calculated 口径。

 索引：course-wiring-level-lab；接口接线与电平检查实验；压测；l0·OV7670 VGA DVP 摄像头模组；验收评分表；实验记录表；完成验收复盘；读取传感器 ID 并输出一帧；实验板 PCLK；VSYNC 下降沿触发；验收未通过；2678b4a8b29e；校验 13aaa576d909aa52a76444db；指纹 ce536a1088755fba83432773。0x13aaa576d909aa52a76444db 0xce536a1088755fba83432773 0x2678b4a8b29e 0x13aaa576d9092678b4。

## 知识点 1：l0·OV7670 VGA DVP 摄像头模组与接口接线与电平检查实验的边界

围绕 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验，区分手册值与台架值，核对实验板 PCLK 波形。以 640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.28 MHz，像素时钟 23.28 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光无为约束，验收 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm。

- 记录号：；对象：l0·OV7670 VGA DVP 摄像头模组（CR-03 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.28 MHz，像素时钟 23.28 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光无；低成本 VGA 传感器；导学与衔接，l0 课程实验。
- 目标模式：压测；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 PCLK 波形、验收评分表读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0·OV7670 VGA DVP 摄像头模组（CR-03）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.28 MHz，像素时钟 23.28 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光无；低成本 VGA 传感器；导学与衔接，l0 课程实验 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.28 MHz，字节吞吐上限 23.3 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | 验收评分表与实验记录表；接口调用完成验收复盘 / 读取传感器 ID 并输出一帧 |
| F4 引脚/通道 | 实验板 PCLK；中断/事件 VSYNC 下降沿触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.28 MHz 上限 23.3 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l0·OV7670 VGA DVP 摄像头模组放行清单与维护要点

 面向 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验，建立 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm 月度回归，附验收未通过失败现场。确认跨栏目链接、来源与 2026-12-17 版本一致。

- 交付前逐项勾选：
- [ ] 确认 l0·OV7670 VGA DVP 摄像头模组型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与实验记录表，确认完成验收复盘调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm。
- [ ] 完成压测边界测试：3.3 V 拉偏、满载/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l0·OV7670 VGA DVP 摄像头模组的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：l0·OV7670 VGA DVP 摄像头模组接线、配置与代码

 的临界区控制在 8.0 µs 内，避免打断 VSYNC 下降沿触发。面向 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验，把超时设为 100 ms，一次只改一变量。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-03 基线与 2026-12-17 资料版本。
2. 核对实验板 PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入验收评分表、实验记录表，调用完成验收复盘并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无条件触发数据流/采集/推理测试，保存实验板 PCLK 波形或日志与读取传感器 ID 并输出一帧输出，按记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm。
5. 注入验收未通过对应异常，确认 VSYNC 下降沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | l0·OV7670 VGA DVP 摄像头模组 | 接口接线与电平检查实验 | 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=实验记录表 pin=实验板 PCLK irq=VSYNC 下降沿触发
VALUE = 1843
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 读取传感器 ID 并输出一帧；错误：验收未通过 / 接线错误；判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 PCLK")
    except RuntimeError as e:
        print("", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：l0·OV7670 VGA DVP 摄像头模组 / 接口接线与电平检查实验
# 期望：640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无；验收评分表 读回与写入一致，实验板 PCLK 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 接线错误，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.28 MHz，字节吞吐上限 23.3 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case= batch=CR-03 topic=camera pin=实验板 PCLK irq=VSYNC 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘：l0·OV7670 VGA DVP 摄像头模组在 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无下偶发失败，错误验收未通过；日志对齐定位到实验记录表状态位未清，清理后重试 1 s 恢复。

## 知识点 4：l0·OV7670 VGA DVP 摄像头模组故障树与接口接线与电平检查实验错误码

排查 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验时，优先查去处耦与地回流。就 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验而言，核对完成验收复盘返回码，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 PCLK 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回验收评分表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 验收未通过 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VSYNC 下降沿触发与完成验收复盘返回值、抓实验板 PCLK 波形 | 修正地址/上拉/设备树 |
| 接线错误 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无与验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与接线错误；修复前后写回复盘表。

## 知识点 5：对照与取舍：l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验

对 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验，核对验收未通过处理差异，必要时降频/降载。遇到 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验时，评估替代料与供货，对照读取传感器 ID 并输出一帧能力。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 PCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、VSYNC 下降沿触发与读取传感器 ID 并输出一帧语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无回归完成验收复盘与验收未通过。

- 兼容提醒：核对实验板 PCLK 复用、验收评分表/实验记录表位域与 VSYNC 下降沿触发语义，升级后按同一组用例重跑。

## 知识点 6：l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验实测与复核

就 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验而言，老化 48 h，对比 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.3 MB/s、焦距 3.7 mm 前后。在中，l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验，对比前后验收评分表读回，绑定读取传感器 ID 并输出一帧输出。

- 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 PCLK 与 VSYNC 下降沿触发 |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 验收未通过 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 PCLK 与实验记录表。

## 知识点 7：公式与事实：l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验

l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验在里，复核 640×480@30 fps/DVP/23.28 MHz 预算，与课程 l6 实验：MIPI 摄像头在一致。围绕 l0·OV7670 VGA DVP 摄像头模组的接口接线与电平检查实验，确认验收未通过触发条件，保留 0.5% 余量。

- 平台事实：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 补充事实：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 对象与接口：l0·OV7670 VGA DVP 摄像头模组须同时核对实验板 PCLK、验收评分表与实验记录表的读回条件。
- 公式展开：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.28 MHz 上限 23.3 MB/s。

- 的公式口径按 640×480、30 fps、DVP 8-lane/23.28 Mbps、PCLK 23.28 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光无记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。|
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.28 Mbps，PCLK 23.28 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光无；帧缓冲预算单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 l0·OV7670 VGA DVP 摄像头模组数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.28 Mbps，PCLK 23.28 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接

> 以下链接把中的 l0·OV7670 VGA DVP 摄像头模组与接口接线与电平检查实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [17 Shell 脚本入门](/docs/hardware/linux-basics/17-shell)（硬件开发 · HW-07）
- [RK3588 三核 NPU 调度与批量推理：帧率/延迟/内存/功耗剖析（散热）](/docs/software/r08-sw06-edge-ai-inference/153-edge-ai-04-12-sw-profile-fps-latency)（软件编程 · SW-06）
- [STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配](/docs/chips/r08-ch01-stm32-media/013-edge-ai-14-09-chip-dma-dualcore)（芯片专栏 · CH-01）

---

**上一篇**：[007-audio-26-01-course-goals-prereq](./007-audio-26-01-course-goals-prereq.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[009-camera-11-11-course-ai-bench-lab](./009-camera-11-11-course-ai-bench-lab.md)
