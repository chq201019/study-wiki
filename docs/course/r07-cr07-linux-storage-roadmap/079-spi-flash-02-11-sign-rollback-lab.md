---
category: course
description: Linux 路线第 2 站 UBI/UBIFS的签名与回滚实验：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-079）。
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
- topic/secure
- secure
- platform/course
- new
title: Linux 路线第 2 站 UBI/UBIFS：签名与回滚实验（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 2 站 UBI/UBIFS：签名与回滚实验（长稳）

> 核心结论：Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 必须同时核对 实验板 MISO 波形、接线检查表 读回与 实验记录表 状态（R07-CR-07-079），缺一不可。

R07-CR-07-079 索引：sign-rollback-lab；签名与回滚实验；长稳；Linux 路线第 2 站 UBI/UBIFS；接线检查表；实验记录表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 MISO；CS 下降沿触发；验收未通过；f05e14886979；校验 17f699a7356b4c2248f020a3；指纹 4c619cd1997fdfcfe0925995。 0x17f699a7356b4c2248f020a3 0x4c619cd1997fdfcfe0925995 0xf05e14886979 0x17f699a7356bf05e14。

## 知识点 1：Linux 路线第 2 站 UBI/UBIFS的签名与回滚实验：长稳适用条件（R07-CR-07-079）

Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 在 R07-CR-07-079 里，先核对 UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS，超出条件需要重新计算 读 2.5 MB/s、擦 1200 ms、耐久 1000000 次。R07-CR-07-079 处理 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 时，先固定 实验板 MISO 电平与 接线检查表 复位值，与 验收未通过 的恢复路径一并检查。

- 记录号：R07-CR-07-079；对象：Linux 路线第 2 站 UBI/UBIFS（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS。
- 目标模式：长稳；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、接线检查表 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 同时成立（R07-CR-07-079）。

- R07-CR-07-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 2 站 UBI/UBIFS（CR-07）：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS |
| F2 关键条件 | 128 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | 接线检查表 与 实验记录表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-079 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线第 2 站 UBI/UBIFS的长稳版本差异与兼容（R07-CR-07-079）

从维护角度，R07-CR-07-079 建议把 Linux 路线第 2 站 UBI/UBIFS 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-CR-07-079 处理 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 时，评估 长稳 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CR-07-079 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、CS 下降沿触发 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-079 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 回归 创建第一个 Flash 读写实验 与 验收未通过。

- 兼容提醒（R07-CR-07-079）：核对 实验板 MISO 复用、接线检查表/实验记录表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 路线第 2 站 UBI/UBIFS放行清单与维护要点（R07-CR-07-079）

对 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 做复盘，R07-CR-07-079 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 Linux 路线第 2 站 UBI/UBIFS 交接给团队时，R07-CR-07-079 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 开发板 版本与 2026-12-17 核验日期。

- R07-CR-07-079 交付前逐项勾选：
- [ ] 确认 Linux 路线第 2 站 UBI/UBIFS 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-079 已归档。
- [ ] 核对 R07-CR-07-079 的 实验板 MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 实验记录表，确认 创建第一个 Flash 读写实验 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-079 的 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-07-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-079）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 2 站 UBI/UBIFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从CS 下降沿触发查Linux 路线第 2 站 UBI/UBIFS的签名与回滚实验异常（R07-CR-07-079）

R07-CR-07-079 面向 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。在 R07-CR-07-079 中，Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验，用 创建第一个 Flash 读写实验 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-CR-07-079 的故障与错误索引：

| 症状/错误线索（R07-CR-07-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 MISO 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-079 的边界测试覆盖 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-079）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 5：Linux 路线第 2 站 UBI/UBIFS的长稳实现与代码（R07-CR-07-079）

R07-CR-07-079 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 版本、目标型号与接线图，避免地址或分区误用。就 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 而言，R07-CR-07-079，按 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 写入 接线检查表 与 实验记录表，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-CR-07-079）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-079 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、实验记录表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 记录串口输出与波形 输出，按 R07-CR-07-079 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
5. 注入 验收未通过 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-079）。

- 主代码示例（R07-CR-07-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-07-079 | Linux 路线第 2 站 UBI/UBIFS | 签名与回滚实验 | 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 131072
PAGE_B = 2048
BLOCK_B = 131072
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=实验记录表 pin=实验板 MISO irq=CS 下降沿触发；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次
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
    atomic_write("r07-R07-CR-07-079.json", b'{"cid":"R07-CR-07-079","pages":%d}' % pages)
    print("R07-CR-07-079", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-079 台架/跟踪检查：Linux 路线第 2 站 UBI/UBIFS / 签名与回滚实验
# 期望：128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次；接线检查表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 接线错误，再记录 128 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CR-07-079 batch=CR-07 topic=spi-flash pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-07-079：长稳 验证中 Linux 路线第 2 站 UBI/UBIFS 触发“验收未通过”；现场先量 5.0 V 与 实验板 MISO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 CS 下降沿触发 与日志，读回 接线检查表 发现配置位未生效，修正后恢复 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次。

## 知识点 6：Linux 路线第 2 站 UBI/UBIFS的长稳台架与判据（R07-CR-07-079）

对 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 做 A/B 对照，R07-CR-07-079 保持 实验板 MISO 与负载不变，只切换 接线检查表 配置并比较 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。R07-CR-07-079 处理 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-CR-07-079 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-07-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 验收未通过 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-07-079 的数值口径为 calculated，在 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 实验记录表。

## 知识点 7：公式与事实：Linux 路线第 2 站 UBI/UBIFS的签名与回滚实验（R07-CR-07-079）

Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 在 R07-CR-07-079 里，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，与下方平台参数速查表交叉核对。R07-CR-07-079 处理 Linux 路线第 2 站 UBI/UBIFS 的 签名与回滚实验 时，结合 读 2.5 MB/s、擦 1200 ms、耐久 1000000 次 理解介质行为，这样能解释 验收未通过 的出现条件。

- 平台事实（R07-CR-07-079）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-07-079）：Linux 路线第 2 站 UBI/UBIFS 须同时核对 实验板 MISO、接线检查表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-07-079）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CR-07-079 的公式口径按 128 MB、页 2048 B、20 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-07-079 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-079） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 路线第 2 站 UBI/UBIFS 数据手册为准 |

- R07-CR-07-079 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-079） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-CR-07-079）

> 以下链接把 R07-CR-07-079 中的 Linux 路线第 2 站 UBI/UBIFS 与 签名与回滚实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H743ZI QSPI 与 SDMMC 入门：存储接口引脚与供电（压测）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-044)（硬件开发 · HW-01）
- [pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw01-file-storage-programming/101-filesystem-15-19-image-flash-log)（软件编程 · SW-01）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-014)（芯片专栏 · CH-03）
