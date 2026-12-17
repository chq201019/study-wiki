---
category: course
description: Linux 路线第 2 站 UBI/UBIFS的能力地图与面试：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-049）。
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
- platform/course
- new
title: Linux 路线第 2 站 UBI/UBIFS：能力地图与面试
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 2 站 UBI/UBIFS：能力地图与面试

> 工程提醒：R07-CR-07-049 要求同时留存固件/SDK 版本、128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 的测量证据。

R07-CR-07-049 索引：capability-interview；能力地图与面试；基础；Linux 路线第 2 站 UBI/UBIFS；验收评分表；接线检查表；完成掉电测试 100 次；填写验收复盘表；实验板 CS；掉电测试触发；验收未通过；d0ed28ef285b；校验 94931116dc988fe09ff3281d；指纹 d1d55c2d73a280dd8ac9b9fc。 0x94931116dc988fe09ff3281d 0xd1d55c2d73a280dd8ac9b9fc 0xd0ed28ef285b 0x94931116dc98d0ed28。

## 知识点 1：R07-CR-07-049：Linux 路线第 2 站 UBI/UBIFS与能力地图与面试的边界

对 Linux 路线第 2 站 UBI/UBIFS 做 能力地图与面试 时，R07-CR-07-049 要求记录对象型号、验收评分表 复位值、实验板 CS 外围电路与 基础 条件。Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试 在 R07-CR-07-049 里，以 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-CR-07-049；对象：Linux 路线第 2 站 UBI/UBIFS（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS。
- 目标模式：基础；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、验收评分表 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次 同时成立（R07-CR-07-049）。

- R07-CR-07-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 2 站 UBI/UBIFS（CR-07）：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS |
| F2 关键条件 | 128 MB NAND Flash，页 512 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | 验收评分表 与 接线检查表；接口调用 完成掉电测试 100 次 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 CS；中断/事件 掉电测试触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-049 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：Linux 路线第 2 站 UBI/UBIFS的能力地图与面试（R07-CR-07-049）

Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试 在 R07-CR-07-049 里，从 验收评分表 与 接线检查表 的状态位入手，与下方平台参数速查表交叉核对。就 Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试 而言，R07-CR-07-049，把 UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS 映射到块设备接口，这样能解释 验收未通过 的出现条件。

- 平台事实（R07-CR-07-049）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-07-049）：Linux 路线第 2 站 UBI/UBIFS 须同时核对 实验板 CS、验收评分表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-07-049）：读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-CR-07-049 的公式口径按 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-07-049 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-049） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 路线第 2 站 UBI/UBIFS 数据手册为准 |

- R07-CR-07-049 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-049） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：Linux 路线第 2 站 UBI/UBIFS放行清单与维护要点（R07-CR-07-049）

量产前复核 Linux 路线第 2 站 UBI/UBIFS，R07-CR-07-049 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。就 Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试 而言，R07-CR-07-049，核对 实验板 CS 波形、验收评分表 读回与 掉电测试触发 计数，让换人操作也能得到相同结果。

- R07-CR-07-049 交付前逐项勾选：
- [ ] 确认 Linux 路线第 2 站 UBI/UBIFS 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-049 已归档。
- [ ] 核对 R07-CR-07-049 的 实验板 CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 接线检查表，确认 完成掉电测试 100 次 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-049 的 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-07-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-049）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 2 站 UBI/UBIFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从掉电测试触发查Linux 路线第 2 站 UBI/UBIFS的能力地图与面试异常（R07-CR-07-049）

按 R07-CR-07-049 的记录，Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试，用 完成掉电测试 100 次 返回值与日志时间戳对齐，确认 掉电测试触发 计数与事件数一致。对 Linux 路线第 2 站 UBI/UBIFS 做边界注入，R07-CR-07-049 覆盖断线、满载、错配置、掉电与 掉电测试触发 抢占，记录检测时间与恢复动作。

- R07-CR-07-049 的故障与错误索引：

| 症状/错误线索（R07-CR-07-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 接线检查表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 CS 波形与 完成掉电测试 100 次 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-049 的边界测试覆盖 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-049）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 5：Linux 路线第 2 站 UBI/UBIFS在寿命、速率与掉电间的权衡（R07-CR-07-049）

在 R07-CR-07-049 中，Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。在 R07-CR-07-049 的对照表中，Linux 路线第 2 站 UBI/UBIFS 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-CR-07-049 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 512 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、掉电测试触发 与 填写验收复盘表 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-049 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 回归 完成掉电测试 100 次 与 验收未通过。

- 兼容提醒（R07-CR-07-049）：核对 实验板 CS 复用、验收评分表/接线检查表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：Linux 路线第 2 站 UBI/UBIFS的能力地图与面试（R07-CR-07-049）

Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试 在 R07-CR-07-049 里，调用 填写验收复盘表 并立即读回状态，将结果写入验收记录与归档。R07-CR-07-049 处理 Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试 时，按 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 写入 验收评分表 与 接线检查表，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CR-07-049）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-049 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、接线检查表，调用 完成掉电测试 100 次 并立即读回。
4. 以 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 填写验收复盘表 输出，按 R07-CR-07-049 记录 JEDEC/ID、页 512 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次。
5. 注入 验收未通过 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-049）。

- 主代码示例（R07-CR-07-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-07-049 | Linux 路线第 2 站 UBI/UBIFS | 能力地图与面试 | 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 131072
PAGE_B = 512
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=接线检查表 pin=实验板 CS irq=掉电测试触发；完成掉电测试 100 次 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次
    if pages <= 0:
        raise OSError("验收未通过")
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
    atomic_write("r07-R07-CR-07-049.json", b'{"cid":"R07-CR-07-049","pages":%d}' % pages)
    print("R07-CR-07-049", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-049 台架/跟踪检查：Linux 路线第 2 站 UBI/UBIFS / 能力地图与面试
# 期望：128 MB、页 512 B、100 MHz、擦 45 ms、100000 次；验收评分表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 接线错误，再记录 128 MB NAND Flash，页 512 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case=R07-CR-07-049 batch=CR-07 topic=spi-flash pin=实验板 CS irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-07-049：基础 验证中 Linux 路线第 2 站 UBI/UBIFS 触发“验收未通过”；现场先量 1.8 V 与 实验板 CS，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 掉电测试触发 与日志，读回 验收评分表 发现配置位未生效，修正后恢复 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次。

## 知识点 7：台架复核：Linux 路线第 2 站 UBI/UBIFS的能力地图与面试（R07-CR-07-049）

在 R07-CR-07-049 中，Linux 路线第 2 站 UBI/UBIFS 的 能力地图与面试 读数同时导出 CSV 与截图，文件名包含记录号、日期与 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次。在 R07-CR-07-049 中，Linux 路线第 2 站 UBI/UBIFS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CR-07-049 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-07-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 验收未通过 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-07-049 的数值口径为 datasheet，在 128 MB、页 512 B、100 MHz、擦 45 ms、100000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 CS 与 接线检查表。

## 交叉链接（R07-CR-07-049）

> 以下链接把 R07-CR-07-049 中的 Linux 路线第 2 站 UBI/UBIFS 与 能力地图与面试 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT29F4G08 NAND Flash 基础：擦除块/页大小与地址映射（满盘）](/docs/hardware/r07-hw02-flash-basics/164-spi-flash-07-04-erase-page-map)（硬件开发 · HW-02）
- [日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（满盘）](/docs/software/r07-sw04-fs-powerloss-principles/050-filesystem-11-10-crc-ecc-recovery)（软件编程 · SW-04）
- [ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/036-eeprom-04-17-clock-power-flash-write)（芯片专栏 · CH-05）
