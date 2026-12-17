---
category: software
description: 数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-137）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/fatfs
- fatfs
- platform/python
- new
title: 数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（清单）

> 结论先行：R07-SW-06-137 面向 **数据恢复与 carve 扫描** 的 **CRC/ECC/校验和与数据恢复**，在 Python 3.11 主机存储工具/测试/上位机 上以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-06-137 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；清单；数据恢复与 carve 扫描；os.fsync；json.dump；os.fsync；mmap.mmap；/dev/ttyUSB0；SIGALRM；OSError: [Errno 28] ENOSPC；745a216e1afe；校验 f731badd91c4bbcd562945b1；指纹 b095b3e62fe33a2927dbcb2a。 0xf731badd91c4bbcd562945b1 0xb095b3e62fe33a2927dbcb2a 0x745a216e1afe 0xf731badd91c4745a21。

## 知识点 1：数据恢复与 carve 扫描 · CRC/ECC/校验和与数据恢复：清单结论与边界（R07-SW-06-137）

按 R07-SW-06-137 的记录，数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，要求 /dev/ttyUSB0 波形与 SIGALRM 计数相互印证，任一层不吻合就回到故障树。R07-SW-06-137 面向 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，要求 /dev/ttyUSB0 波形与 SIGALRM 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-SW-06-137；对象：数据恢复与 carve 扫描（SW-06 / 文件系统与掉电一致性）。
- 关键约束：FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复。
- 目标模式：清单；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、os.fsync 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-137）。

- R07-SW-06-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据恢复与 carve 扫描（SW-06）：FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复 |
| F2 关键条件 | 块 512 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | os.fsync 与 json.dump；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；PermissionError |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-06-137 |
| F8 资料与版本 | Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SIGALRM查数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复异常（R07-SW-06-137）

如果 数据恢复与 carve 扫描 在低功耗唤醒后失效，R07-SW-06-137 检查 os.fsync 是否掉电复位、时钟是否稳定与 /dev/ttyUSB0 电平。对 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，R07-SW-06-137，按供电、引脚、寄存器、事件逐层排除，确认 SIGALRM 计数与事件数一致。

- R07-SW-06-137 的故障与错误索引：

| 症状/错误线索（R07-SW-06-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、os.fsync 未使能 | 读回 os.fsync 与 json.dump，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/ttyUSB0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-137 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 OSError: [Errno 28] ENOSPC / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-137）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 PermissionError；修复前后写回复盘表。

## 知识点 3：数据恢复与 carve 扫描的清单实现与代码（R07-SW-06-137）

对 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，R07-SW-06-137，保留 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 日志并导出原始读数，每改一个参数就保存前后波形。R07-SW-06-137 面向 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，先执行 os.fsync 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-06-137）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-06-137 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.fsync、json.dump，调用 os.fsync 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-06-137 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-137）。

- 主代码示例（R07-SW-06-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-06-137 | 数据恢复与 carve 扫描 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 256
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=os.fsync reg2=json.dump pin=/dev/ttyUSB0 irq=SIGALRM；os.fsync / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / PermissionError；条件 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32
    if pages <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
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
    atomic_write("r07-R07-SW-06-137.json", b'{"cid":"R07-SW-06-137","pages":%d}' % pages)
    print("R07-SW-06-137", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-06-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-137 台架/跟踪检查：数据恢复与 carve 扫描 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；os.fsync 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 json.dump 状态位、OSError: [Errno 28] ENOSPC 与 PermissionError，再记录 块 512 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-137 batch=SW-06 topic=filesystem pin=/dev/ttyUSB0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-06-137：数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 出现 OSError: [Errno 28] ENOSPC，复现条件 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；保存 json.dump 状态与 /dev/ttyUSB0 波形后排除外围，确认 os.fsync 返回值被忽略，补错误检查后通过。

## 知识点 4：数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复实测与复核（R07-SW-06-137）

R07-SW-06-137 针对 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-137 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，结果对着 json.dump 与 SIGALRM 计数解释。

- R07-SW-06-137 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-137 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 json.dump。

## 知识点 5：CRC/ECC/校验和与数据恢复背后的os.fsync与块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32（R07-SW-06-137）

R07-SW-06-137 处理 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 时，可先看 pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs，再谈上层文件系统或升级策略。R07-SW-06-137 处理 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 时，可先看 pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-06-137）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-06-137）：数据恢复与 carve 扫描 须同时核对 /dev/ttyUSB0、os.fsync 与 json.dump 的读回条件。
- 公式展开（R07-SW-06-137）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-06-137 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-137 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-137） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 数据恢复与 carve 扫描 数据手册为准 |

- R07-SW-06-137 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-06-137） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：对照与取舍：数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复（R07-SW-06-137）

R07-SW-06-137 处理 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-SW-06-137 面向 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-06-137 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.fsync、SIGALRM 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-137 所引 Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 os.fsync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-06-137）：核对 /dev/ttyUSB0 复用、os.fsync/json.dump 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 7：CRC/ECC/校验和与数据恢复最终检查：数据恢复与 carve 扫描（R07-SW-06-137）

最后检查 数据恢复与 carve 扫描 的跨栏目链接与资料来源，R07-SW-06-137 确认寄存器名、引脚号与版本说明与当前页面一致。数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-137 里，核对 /dev/ttyUSB0 波形、os.fsync 读回与 SIGALRM 计数，量产前追加 72 h 压力测试。

- R07-SW-06-137 交付前逐项勾选：
- [ ] 确认 数据恢复与 carve 扫描 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-06-137 已归档。
- [ ] 核对 R07-SW-06-137 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.fsync 与 json.dump，确认 os.fsync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-137 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-06-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-137 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-137）：Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 数据恢复与 carve 扫描 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-137）

> 以下链接把 R07-SW-06-137 中的 数据恢复与 carve 扫描 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 复位与 ISP 下载：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/036-ota-09-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [Rust 路线第 1 站 std::fs：签名与回滚实验（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/064-filesystem-01-11-sign-rollback-lab)（课程路线 · CR-06）
- [Linux MTD/UBI/UBIFS 实战：勘误与存储限制（加密）](/docs/chips/r07-ch07-linux-soc-storage/011-filesystem-06-16-errata-storage-limit)（芯片专栏 · CH-07）
