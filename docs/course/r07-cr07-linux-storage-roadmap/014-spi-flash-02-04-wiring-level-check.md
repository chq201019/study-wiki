---
category: course
description: Linux 路线第 2 站 UBI/UBIFS的接线与电平检查：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-014）。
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
title: Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（回滚）

> 阅读提示：R07-CR-07-014 属于 课程路线 · CR-07「Linux 驱动路线之 MTD/块设备/文件系统/OTA 子系统：MTD/UBI/UBIFS/ext4、A/B 升级与 U-Boot」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CR-07-014 索引：wiring-level-check；接线与电平检查；回滚；Linux 路线第 2 站 UBI/UBIFS；故障复盘表；接线检查表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 SCK；掉电测试触发；挂载失败告警；bf8cfa17f87f；校验 beafd2442ffc2f8e8ab41346；指纹 d47283a50177a992f0fa429a。 0xbeafd2442ffc2f8e8ab41346 0xd47283a50177a992f0fa429a 0xbf8cfa17f87f 0xbeafd2442ffcbf8cfa。

## 知识点 1：Linux 路线第 2 站 UBI/UBIFS的接线与电平检查：回滚适用条件（R07-CR-07-014）

R07-CR-07-014 面向 Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查，以 3.3 V 供电与 接线检查表 状态为起判条件，与 挂载失败告警 的恢复路径一并检查。从工程判定看，Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查 在 R07-CR-07-014 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-CR-07-014；对象：Linux 路线第 2 站 UBI/UBIFS（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS。
- 目标模式：回滚；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、故障复盘表 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 同时成立（R07-CR-07-014）。

- R07-CR-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 2 站 UBI/UBIFS（CR-07）：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS |
| F2 关键条件 | 128 MB NAND Flash，页 2048 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | 故障复盘表 与 接线检查表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 掉电测试触发 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-014 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线第 2 站 UBI/UBIFS故障树与接线与电平检查错误码（R07-CR-07-014）

按 R07-CR-07-014 的记录，Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查，确认时钟、写保护与空间余量，确认 掉电测试触发 计数与事件数一致。就 Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查 而言，R07-CR-07-014，用 创建第一个 Flash 读写实验 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-CR-07-014 的故障与错误索引：

| 症状/错误线索（R07-CR-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 接线检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 SCK 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-014 的边界测试覆盖 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 3：Linux 路线第 2 站 UBI/UBIFS原理：接线与电平检查与接线检查表（R07-CR-07-014）

Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查 在 R07-CR-07-014 里，从 故障复盘表 与 接线检查表 的状态位入手，与下方平台参数速查表交叉核对。在 R07-CR-07-014 中，Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查，从 故障复盘表 与 接线检查表 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-CR-07-014）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-07-014）：Linux 路线第 2 站 UBI/UBIFS 须同时核对 实验板 SCK、故障复盘表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-07-014）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-CR-07-014 的公式口径按 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-07-014 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-014） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 路线第 2 站 UBI/UBIFS 数据手册为准 |

- R07-CR-07-014 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-014） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：测量记录：接线与电平检查在Linux 路线第 2 站 UBI/UBIFS上的表现（R07-CR-07-014）

对 Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查，R07-CR-07-014，同时记录 实验板 SCK 波形与 故障复盘表 读回，不把计算值冒充实测波形。就 Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查 而言，R07-CR-07-014，用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 采样 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次，确保第二个人能按记录复现。

- R07-CR-07-014 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 挂载失败告警 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-07-014 的数值口径为 calculated，在 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 接线检查表。

## 知识点 5：可复现步骤：Linux 路线第 2 站 UBI/UBIFS的接线与电平检查（R07-CR-07-014）

在 R07-CR-07-014 的复现实验中，先断开负载只留 实验板 SCK 与参考地，确认 故障复盘表 复位值后再接入存储介质。就 Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查 而言，R07-CR-07-014，保留 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-07-014）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-014 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、接线检查表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 记录串口输出与波形 输出，按 R07-CR-07-014 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次。
5. 注入 挂载失败告警 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-014）。

- 主代码示例（R07-CR-07-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-07-014 | Linux 路线第 2 站 UBI/UBIFS | 接线与电平检查 | 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 131072
PAGE_B = 2048
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=接线检查表 pin=实验板 SCK irq=掉电测试触发；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次
    if pages <= 0:
        raise OSError("挂载失败告警")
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
    atomic_write("r07-R07-CR-07-014.json", b'{"cid":"R07-CR-07-014","pages":%d}' % pages)
    print("R07-CR-07-014", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-014 台架/跟踪检查：Linux 路线第 2 站 UBI/UBIFS / 接线与电平检查
# 期望：128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次；故障复盘表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 接线检查表 状态位、挂载失败告警 与 验收未通过，再记录 128 MB NAND Flash，页 2048 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 300000 次，保留 10 年
echo "case=R07-CR-07-014 batch=CR-07 topic=spi-flash pin=实验板 SCK irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-07-014：回滚 验证中 Linux 路线第 2 站 UBI/UBIFS 触发“挂载失败告警”；现场先量 3.3 V 与 实验板 SCK，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 掉电测试触发 与日志，读回 故障复盘表 发现配置位未生效，修正后恢复 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次。

## 知识点 6：接线与电平检查最终检查：Linux 路线第 2 站 UBI/UBIFS（R07-CR-07-014）

Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查 在 R07-CR-07-014 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。对 Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查，R07-CR-07-014，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-CR-07-014 交付前逐项勾选：
- [ ] 确认 Linux 路线第 2 站 UBI/UBIFS 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-014 已归档。
- [ ] 核对 R07-CR-07-014 的 实验板 SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 接线检查表，确认 创建第一个 Flash 读写实验 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-014 的 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-014）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 2 站 UBI/UBIFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 路线第 2 站 UBI/UBIFS与相邻存储方案对照（R07-CR-07-014）

Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查 在 R07-CR-07-014 里，检查 创建第一个 Flash 读写实验 与 记录串口输出与波形 的超时单位与返回码，避免只凭典型值做选型结论。在 R07-CR-07-014 中，Linux 路线第 2 站 UBI/UBIFS 的 接线与电平检查，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-CR-07-014 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、掉电测试触发 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-014 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、20 MHz、擦 600 ms、300000 次 回归 创建第一个 Flash 读写实验 与 挂载失败告警。

- 兼容提醒（R07-CR-07-014）：核对 实验板 SCK 复用、故障复盘表/接线检查表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-07-014）

> 以下链接把 R07-CR-07-014 中的 Linux 路线第 2 站 UBI/UBIFS 与 接线与电平检查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI Flash 与 USB MSC 双通道：多介质共存与引脚复用冲突（排错）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-027)（硬件开发 · HW-07）
- [写放大计算与优化：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw06-storage-reliability/082-filesystem-05-09-powerloss-fsync-rename)（软件编程 · SW-06）
- [Linux ext4 参数与掉电恢复：实测基线与验收（满盘）](/docs/chips/r07-ch07-linux-soc-storage/003-filesystem-07-20-measured-storage-baseline)（芯片专栏 · CH-07）
