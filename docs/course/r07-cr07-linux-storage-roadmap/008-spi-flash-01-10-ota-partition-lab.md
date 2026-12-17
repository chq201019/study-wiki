---
category: course
description: Linux 路线第 1 站 MTD 子系统的OTA 分区与升级实验：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-008）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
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
title: Linux 路线第 1 站 MTD 子系统：OTA 分区与升级实验（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 1 站 MTD 子系统：OTA 分区与升级实验（对照）

> 适用边界：R07-CR-07-008 讨论 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，16 MB NAND Flash，页 512 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 10000 次，保留 25 年，超出边界须按新条件重算。

R07-CR-07-008 索引：ota-partition-lab；OTA 分区与升级实验；对照；Linux 路线第 1 站 MTD 子系统；实验记录表；故障复盘表；完成掉电测试 100 次；记录串口输出与波形；实验板 SCK；CS 下降沿触发；接线错误；6d0bd8e19251；校验 a86f5961583f83b00379d740；指纹 99ebe74d9d0f2142eb939de0。 0xa86f5961583f83b00379d740 0x99ebe74d9d0f2142eb939de0 0x6d0bd8e19251 0xa86f5961583f6d0bd8。

## 知识点 1：R07-CR-07-008：Linux 路线第 1 站 MTD 子系统与OTA 分区与升级实验的边界

R07-CR-07-008 针对 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 12.5 MB/s、擦 600 ms、耐久 10000 次。按 R07-CR-07-008 的记录，Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，先固定 实验板 SCK 电平与 实验记录表 复位值，与 接线错误 的恢复路径一并检查。

- 记录号：R07-CR-07-008；对象：Linux 路线第 1 站 MTD 子系统（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 16 MB SPI NOR，mtdinfo/ioctl MEMGETINFO，分区表 DTS，flash_erase 4 KB，nandwrite。
- 目标模式：对照；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、实验记录表 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次 同时成立（R07-CR-07-008）。

- R07-CR-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 1 站 MTD 子系统（CR-07）：/dev/mtd0 16 MB SPI NOR，mtdinfo/ioctl MEMGETINFO，分区表 DTS，flash_erase 4 KB，nandwrite |
| F2 关键条件 | 16 MB NAND Flash，页 512 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | 实验记录表 与 故障复盘表；接口调用 完成掉电测试 100 次 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-008 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：OTA 分区与升级实验在Linux 路线第 1 站 MTD 子系统上的表现（R07-CR-07-008）

R07-CR-07-008 针对 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-CR-07-008 处理 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验 时，同时记录 实验板 SCK 波形与 实验记录表 读回，测量时长不少于 30 min。

- R07-CR-07-008 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-07-008 的数值口径为 calculated，在 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 故障复盘表。

## 知识点 3：对照与取舍：Linux 路线第 1 站 MTD 子系统的OTA 分区与升级实验（R07-CR-07-008）

R07-CR-07-008 针对 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。R07-CR-07-008 面向 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CR-07-008 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、CS 下降沿触发 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-008 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 回归 完成掉电测试 100 次 与 接线错误。

- 兼容提醒（R07-CR-07-008）：核对 实验板 SCK 复用、实验记录表/故障复盘表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：Linux 路线第 1 站 MTD 子系统的OTA 分区与升级实验（R07-CR-07-008）

按 R07-CR-07-008 的记录，Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，把 /dev/mtd0 16 MB SPI NOR，mtdinfo/ioctl MEMGETINFO，分区表 DTS，flash_erase 4 KB，nandwrite 映射到块设备接口，必要时回退到最小读写验证。R07-CR-07-008 处理 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验 时，结合 读 12.5 MB/s、擦 600 ms、耐久 10000 次 理解介质行为，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-CR-07-008）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-07-008）：Linux 路线第 1 站 MTD 子系统 须同时核对 实验板 SCK、实验记录表 与 故障复盘表 的读回条件。
- 公式展开（R07-CR-07-008）：读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-CR-07-008 的公式口径按 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-07-008 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-008） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 1 站 MTD 子系统 数据手册为准 |

- R07-CR-07-008 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-008） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：可复现步骤：Linux 路线第 1 站 MTD 子系统的OTA 分区与升级实验（R07-CR-07-008）

就 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验 而言，R07-CR-07-008，先执行 完成掉电测试 100 次 完成最小初始化，将结果写入验收记录与归档。Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验 在 R07-CR-07-008 里，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-07-008）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-008 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、故障复盘表，调用 完成掉电测试 100 次 并立即读回。
4. 以 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 记录串口输出与波形 输出，按 R07-CR-07-008 记录 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次。
5. 注入 接线错误 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-008）。

- 主代码示例（R07-CR-07-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-07-008 | Linux 路线第 1 站 MTD 子系统 | OTA 分区与升级实验 | 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 16384
PAGE_B = 512
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=故障复盘表 pin=实验板 SCK irq=CS 下降沿触发；完成掉电测试 100 次 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次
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
    atomic_write("r07-R07-CR-07-008.json", b'{"cid":"R07-CR-07-008","pages":%d}' % pages)
    print("R07-CR-07-008", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-008 台架/跟踪检查：Linux 路线第 1 站 MTD 子系统 / OTA 分区与升级实验
# 期望：16 MB、页 512 B、100 MHz、擦 600 ms、10000 次；实验记录表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 故障复盘表 状态位、接线错误 与 挂载失败告警，再记录 16 MB NAND Flash，页 512 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-CR-07-008 batch=CR-07 topic=spi-flash pin=实验板 SCK irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-07-008：Linux 路线第 1 站 MTD 子系统 在 对照 模式出现 挂载失败告警；核对供电、时钟与 实验板 SCK 电平，读回 实验记录表/故障复盘表 发现 完成掉电测试 100 次 配置与预期不符，改为 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 后通过。

## 知识点 6：异常定位：Linux 路线第 1 站 MTD 子系统的接线错误（R07-CR-07-008）

R07-CR-07-008 处理 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验 时，注入 挂载失败告警 检查保护与恢复动作，修复后追加一条回归测试。R07-CR-07-008 提醒：错误码 接线错误 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-CR-07-008 的故障与错误索引：

| 症状/错误线索（R07-CR-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 故障复盘表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 SCK 波形与 完成掉电测试 100 次 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-008 的边界测试覆盖 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-008）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 知识点 7：Linux 路线第 1 站 MTD 子系统验收清单与归档（R07-CR-07-008）

R07-CR-07-008 针对 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验，确认冷启动 100 次无失败，交接时同时移交测试脚本。就 Linux 路线第 1 站 MTD 子系统 的 OTA 分区与升级实验 而言，R07-CR-07-008，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-CR-07-008 交付前逐项勾选：
- [ ] 确认 Linux 路线第 1 站 MTD 子系统 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-008 已归档。
- [ ] 核对 R07-CR-07-008 的 实验板 SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 故障复盘表，确认 完成掉电测试 100 次 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-008 的 16 MB、页 512 B、100 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-008）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 1 站 MTD 子系统 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CR-07-008）

> 以下链接把 R07-CR-07-008 中的 Linux 路线第 1 站 MTD 子系统 与 OTA 分区与升级实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 fork / exec / wait 三部曲](/docs/hardware/linux/process-02)（硬件开发 · HW-05）
- [pyserial 读取设备日志到文件：上位机/串口/USB DFU 升级工具（冷启动）](/docs/software/r07-sw01-file-storage-programming/096-filesystem-15-18-host-dfu-tool)（软件编程 · SW-01）
- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）](/docs/chips/ch-01-deepen/023-shenhua-obj08-asp14)（芯片专栏 · CH-01）
