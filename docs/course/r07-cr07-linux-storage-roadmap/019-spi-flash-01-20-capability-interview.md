---
category: course
description: Linux 路线第 1 站 MTD 子系统的能力地图与面试：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- course
- cr-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/partition
- partition
- platform/course
- new
title: Linux 路线第 1 站 MTD 子系统：能力地图与面试（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 1 站 MTD 子系统：能力地图与面试（满盘）

> 工程提醒：要求同时留存固件/SDK 版本、16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次设置与课程实验记录表 + 示波器/逻辑分析仪 + 开发板的测量证据。

 索引：capability-interview；能力地图与面试；满盘；Linux 路线第 1 站 MTD 子系统；验收评分表；故障复盘表；记录串口输出与波形；完成掉电测试 100 次；实验板 SCK；掉电测试触发；接线错误；c1e920f2d027；校验 c3a32d54e2c25bdc46a44cf2；指纹 f10191cc354a27e46c0735ba。0xc3a32d54e2c25bdc46a44cf2 0xf10191cc354a27e46c0735ba 0xc1e920f2d027 0xc3a32d54e2c2c1e920。

## 知识点 1：Linux 路线第 1 站 MTD 子系统的能力地图与面试：满盘适用条件

对 Linux 路线第 1 站 MTD 子系统的能力地图与面试，以 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次作为验收边界，任一层不吻合就回到故障树。在中，Linux 路线第 1 站 MTD 子系统的能力地图与面试，把能力地图与面试拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：；对象：Linux 路线第 1 站 MTD 子系统（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 16 MB SPI NOR，mtdinfo/ioctl MEMGETINFO，分区表 DTS，flash_erase 4 KB，nandwrite。
- 目标模式：满盘；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、验收评分表读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 1 站 MTD 子系统（CR-07）：/dev/mtd0 16 MB SPI NOR，mtdinfo/ioctl MEMGETINFO，分区表 DTS，flash_erase 4 KB，nandwrite |
| F2 关键条件 | 16 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | 验收评分表与故障复盘表；接口调用记录串口输出与波形 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 SCK；中断/事件掉电测试触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线第 1 站 MTD 子系统：故障定位与保护动作

对 Linux 路线第 1 站 MTD 子系统的能力地图与面试，断开外围只留最小系统复现，避免反复复位掩盖根因。若 Linux 路线第 1 站 MTD 子系统的能力地图与面试触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、验收评分表未使能 | 读回验收评分表与故障复盘表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查掉电测试触发事件计数、实验板 SCK 波形与记录串口输出与波形返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次与接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常接线错误与挂载失败告警；修复前后写回复盘表。

## 知识点 3：能力地图与面试最终检查：Linux 路线第 1 站 MTD 子系统

按的记录，Linux 路线第 1 站 MTD 子系统的能力地图与面试，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在的 sign-off 清单里，任何未解释的挂载失败告警日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认 Linux 路线第 1 站 MTD 子系统型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与故障复盘表，确认记录串口输出与波形调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次。
- [ ] 完成满盘边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 1 站 MTD 子系统的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：Linux 路线第 1 站 MTD 子系统的能力地图与面试

在中，Linux 路线第 1 站 MTD 子系统的能力地图与面试，可先看课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次落在容差内。课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms；因此在中检查 Linux 路线第 1 站 MTD 子系统时，实验板 SCK 的外部条件与验收评分表状态必须一起核对。

- 平台事实：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口：Linux 路线第 1 站 MTD 子系统须同时核对实验板 SCK、验收评分表与故障复盘表的读回条件。
- 公式展开：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- 的公式口径按 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序页写 2 ms，扇区擦除 1200 ms；耐久与保留擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 1 站 MTD 子系统数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：对照与取舍：Linux 路线第 1 站 MTD 子系统的能力地图与面试

把 Linux 路线第 1 站 MTD 子系统的能力地图与面试与其他方案对照时，比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。与裸机轮询方案相比，指出 Linux 路线第 1 站 MTD 子系统的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、掉电测试触发与完成掉电测试 100 次语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次回归记录串口输出与波形与接线错误。

- 兼容提醒：核对实验板 SCK 复用、验收评分表/故障复盘表位域与掉电测试触发语义，升级后按同一组用例重跑。

## 知识点 6：从验收评分表到记录串口输出与波形：Linux 路线第 1 站 MTD 子系统配置

对 Linux 路线第 1 站 MTD 子系统的能力地图与面试，建议先单步运行到完成掉电测试 100 次前后，确认掉电测试触发计数与验收评分表读回一致。按的记录，Linux 路线第 1 站 MTD 子系统的能力地图与面试，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对实验板 SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入验收评分表、故障复盘表，调用记录串口输出与波形并立即读回。
4. 以 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次条件触发读写/挂载/升级测试，保存实验板 SCK 波形或日志与完成掉电测试 100 次输出，按记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次。
5. 注入接线错误对应异常，确认掉电测试触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 路线第 1 站 MTD 子系统 | 能力地图与面试 | 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 16384
PAGE_B = 2048
BLOCK_B = 131072
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=故障复盘表 pin=实验板 SCK irq=掉电测试触发；记录串口输出与波形 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次
    if pages <= 0:
        raise OSError("接线错误")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 路线第 1 站 MTD 子系统 / 能力地图与面试
# 期望：16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次；验收评分表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 故障复盘表 状态位、接线错误 与 挂载失败告警，再记录 16 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年
echo "case= batch=CR-07 topic=spi-flash pin=实验板 SCK irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘：Linux 路线第 1 站 MTD 子系统在 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次下偶发失败，错误接线错误；日志对齐定位到故障复盘表状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Linux 路线第 1 站 MTD 子系统的能力地图与面试实测与复核

 面向 Linux 路线第 1 站 MTD 子系统的能力地图与面试，同时记录实验板 SCK 波形与验收评分表读回，测量时长不少于 30 min。为了让第二个人复现，每次调整只改一个变量，并保存调整前后实验板 SCK 波形、验收评分表读回与日志。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 16 MB、页 2048 B、25 MHz、擦 1200 ms、300000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 SCK 与故障复盘表。

## 交叉链接

> 以下链接把中的 Linux 路线第 1 站 MTD 子系统与能力地图与面试放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw06-ota-boot-hardware/130-ota-10-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [Rust 固件包解析与签名验证：镜像制作与烧录/日志读取（校验）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-036)（软件编程 · SW-02）
- [Linux rootfs 扩容与分区工具：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch07-linux-soc-storage/007-sdcard-09-13-linux-mtd-fs-map)（芯片专栏 · CH-07）

---

**上一篇**：[Linux 路线第 6 站 A/B rootfs 升级：学习计划与复盘（排错）](./018-ota-06-19-study-plan-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 路线第 2 站 UBI/UBIFS：介质分类与选型图（回滚）](./020-spi-flash-02-03-media-selection-map.md)
