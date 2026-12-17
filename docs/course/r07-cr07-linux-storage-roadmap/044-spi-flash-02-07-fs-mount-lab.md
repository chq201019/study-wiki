---
category: course
description: Linux 路线第 2 站 UBI/UBIFS的文件系统挂载实验：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-044）。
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
title: Linux 路线第 2 站 UBI/UBIFS：文件系统挂载实验（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 2 站 UBI/UBIFS：文件系统挂载实验（清单）

> 实测导向（R07-CR-07-044）：Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验 采用 datasheet 口径，数值条件为 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次，禁止把计算值当实测。

R07-CR-07-044 索引：fs-mount-lab；文件系统挂载实验；清单；Linux 路线第 2 站 UBI/UBIFS；验收评分表；接线检查表；记录串口输出与波形；完成掉电测试 100 次；实验板 MISO；掉电测试触发；接线错误；9f97c80a5eb1；校验 46fce77de08fc7ebc191d4d9；指纹 297f0b537a74b06039ac6979。 0x46fce77de08fc7ebc191d4d9 0x297f0b537a74b06039ac6979 0x9f97c80a5eb1 0x46fce77de08f9f97c8。

## 知识点 1：R07-CR-07-044：Linux 路线第 2 站 UBI/UBIFS与文件系统挂载实验的边界

按 R07-CR-07-044 的记录，Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验，先固定 实验板 MISO 电平与 验收评分表 复位值，与 接线错误 的恢复路径一并检查。R07-CR-07-044 处理 Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验 时，把 Linux 路线第 2 站 UBI/UBIFS 放进 存储/文件系统/OTA 的可靠性预算，与 接线错误 的恢复路径一并检查。

- 记录号：R07-CR-07-044；对象：Linux 路线第 2 站 UBI/UBIFS（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS。
- 目标模式：清单；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、验收评分表 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 同时成立（R07-CR-07-044）。

- R07-CR-07-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 2 站 UBI/UBIFS（CR-07）：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS |
| F2 关键条件 | 128 MB NAND Flash，页 2048 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | 验收评分表 与 接线检查表；接口调用 记录串口输出与波形 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 掉电测试触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-044 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Linux 路线第 2 站 UBI/UBIFS的文件系统挂载实验（R07-CR-07-044）

把 Linux 路线第 2 站 UBI/UBIFS 交接给团队时，R07-CR-07-044 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 开发板 版本与 2026-12-17 核验日期。验收 Linux 路线第 2 站 UBI/UBIFS 时，R07-CR-07-044 至少检查 实验板 MISO 波形、验收评分表 读回、掉电测试触发 计数、文件系统状态与日志五类证据。

- R07-CR-07-044 交付前逐项勾选：
- [ ] 确认 Linux 路线第 2 站 UBI/UBIFS 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-044 已归档。
- [ ] 核对 R07-CR-07-044 的 实验板 MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 接线检查表，确认 记录串口输出与波形 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-044 的 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-07-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-044）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 2 站 UBI/UBIFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 路线第 2 站 UBI/UBIFS接线、配置与代码（R07-CR-07-044）

在 清单 实现中，R07-CR-07-044 把 Linux 路线第 2 站 UBI/UBIFS 的关键参数写成配置常量，禁止把 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 散落在多个文件。Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验 在 R07-CR-07-044 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 与预期一致。

- 可复现步骤（R07-CR-07-044）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-044 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、接线检查表，调用 记录串口输出与波形 并立即读回。
4. 以 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-07-044 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次。
5. 注入 接线错误 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-044）。

- 主代码示例（R07-CR-07-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-07-044 | Linux 路线第 2 站 UBI/UBIFS | 文件系统挂载实验 | 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 131072
PAGE_B = 2048
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=接线检查表 pin=实验板 MISO irq=掉电测试触发；记录串口输出与波形 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次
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
    atomic_write("r07-R07-CR-07-044.json", b'{"cid":"R07-CR-07-044","pages":%d}' % pages)
    print("R07-CR-07-044", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-044 台架/跟踪检查：Linux 路线第 2 站 UBI/UBIFS / 文件系统挂载实验
# 期望：128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次；验收评分表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 挂载失败告警，再记录 128 MB NAND Flash，页 2048 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 300000 次，保留 15 年
echo "case=R07-CR-07-044 batch=CR-07 topic=spi-flash pin=实验板 MISO irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-07-044：Linux 路线第 2 站 UBI/UBIFS 在 清单 模式出现 挂载失败告警；核对供电、时钟与 实验板 MISO 电平，读回 验收评分表/接线检查表 发现 记录串口输出与波形 配置与预期不符，改为 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 后通过。

## 知识点 4：Linux 路线第 2 站 UBI/UBIFS的文件系统挂载实验实测与复核（R07-CR-07-044）

对 Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验，R07-CR-07-044，对 Linux 路线第 2 站 UBI/UBIFS 做空载与带载 A/B 对照，结果对着 接线检查表 与 掉电测试触发 计数解释。就 Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验 而言，R07-CR-07-044，连续采样 100 次统计均值与超差次数，结果对着 接线检查表 与 掉电测试触发 计数解释。

- R07-CR-07-044 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-07-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-07-044 的数值口径为 datasheet，在 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 接线检查表。

## 知识点 5：从掉电测试触发查Linux 路线第 2 站 UBI/UBIFS的文件系统挂载实验异常（R07-CR-07-044）

对 Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验，R07-CR-07-044，按供电、引脚、寄存器、事件逐层排除，确认 掉电测试触发 计数与事件数一致。在 R07-CR-07-044 中，Linux 路线第 2 站 UBI/UBIFS 的 接线错误 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-CR-07-044 的故障与错误索引：

| 症状/错误线索（R07-CR-07-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 接线检查表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 MISO 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-044 的边界测试覆盖 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-044）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 知识点 6：Linux 路线第 2 站 UBI/UBIFS跨平台对照与选型（R07-CR-07-044）

R07-CR-07-044 面向 Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。按 R07-CR-07-044 的记录，Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-CR-07-044 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、掉电测试触发 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-044 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 回归 记录串口输出与波形 与 接线错误。

- 兼容提醒（R07-CR-07-044）：核对 实验板 MISO 复用、验收评分表/接线检查表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 7：从验收评分表看Linux 路线第 2 站 UBI/UBIFS的文件系统挂载实验（R07-CR-07-044）

R07-CR-07-044 面向 Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，这样能解释 接线错误 的出现条件。按 R07-CR-07-044 的记录，Linux 路线第 2 站 UBI/UBIFS 的 文件系统挂载实验，从 验收评分表 与 接线检查表 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-CR-07-044）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-07-044）：Linux 路线第 2 站 UBI/UBIFS 须同时核对 实验板 MISO、验收评分表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-07-044）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-CR-07-044 的公式口径按 128 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-07-044 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-044） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 路线第 2 站 UBI/UBIFS 数据手册为准 |

- R07-CR-07-044 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-044） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-CR-07-044）

> 以下链接把 R07-CR-07-044 中的 Linux 路线第 2 站 UBI/UBIFS 与 文件系统挂载实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI Flash WP 与状态寄存器保护：擦除块/页大小与地址映射（双分区）](/docs/hardware/r07-hw05-powerloss-hardware/134-filesystem-14-04-erase-page-map)（硬件开发 · HW-05）
- [深化：CPU 占用测量：安全边界与输入校验（清单）](/docs/software/sw-07-deepen/022-shenhua-obj07-asp18)（软件编程 · SW-07）
- [RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/029-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-03）
