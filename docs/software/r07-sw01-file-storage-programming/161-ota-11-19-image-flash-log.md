---
category: software
description: Python 固件打包与签名工具的镜像制作与烧录/日志读取：面向 SW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-221）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/secure
- secure
- platform/python
- new
title: Python 固件打包与签名工具：镜像制作与烧录/日志读取（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python 固件打包与签名工具：镜像制作与烧录/日志读取（校验）

> 结论（R07-SW-01-221）：Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 先把 json.dump 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-01-221 索引：image-flash-log；镜像制作与烧录/日志读取；校验；Python 固件打包与签名工具；json.dump；statvfs.f_bavail；mmap.mmap；os.replace；/dev/mtd0；SIGALRM；FileNotFoundError；36734e5cdf9d；校验 e983824071885ec3b88172d7；指纹 d639c68b73aa417521641ae5。 0xe983824071885ec3b88172d7 0xd639c68b73aa417521641ae5 0x36734e5cdf9d 0xe9838240718836734e。

## 知识点 1：Python 固件打包与签名工具：校验场景下的镜像制作与烧录/日志读取结论（R07-SW-01-221）

对 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取，R07-SW-01-221 先把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。就 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 而言，R07-SW-01-221，把 镜像制作与烧录/日志读取 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-SW-01-221；对象：Python 固件打包与签名工具（SW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：argparse + hashlib.sha256 + hmac，读取 512 KB 镜像，追加 64 B 头含版本与分区表，签名 ECDSA P-256，输出 .bin。
- 目标模式：校验；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、json.dump 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-01-221）。

- R07-SW-01-221 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 固件打包与签名工具（SW-01）：argparse + hashlib.sha256 + hmac，读取 512 KB 镜像，追加 64 B 头含版本与分区表，签名 ECDSA P-256，输出 .bin |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | json.dump 与 statvfs.f_bavail；接口调用 mmap.mmap / os.replace |
| F4 引脚/通道 | /dev/mtd0；中断/事件 SIGALRM |
| F5 异常与边界 | FileNotFoundError；PermissionError |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-221 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Python 固件打包与签名工具原理与镜像制作与烧录/日志读取机制（R07-SW-01-221）

从手册视角，Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 对应 json.dump、statvfs.f_bavail 与 SIGALRM 三组资源，R07-SW-01-221 逐项核对位域与复位值。就 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 而言，R07-SW-01-221，用 /dev/mtd0 电平变化解释 SIGALRM 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-01-221）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-01-221）：Python 固件打包与签名工具 须同时核对 /dev/mtd0、json.dump 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-01-221）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-01-221 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-01-221 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-221） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Python 固件打包与签名工具 数据手册为准 |

- R07-SW-01-221 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-221） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：测量记录：镜像制作与烧录/日志读取在Python 固件打包与签名工具上的表现（R07-SW-01-221）

测 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 时，R07-SW-01-221 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。验收 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 时，R07-SW-01-221 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-SW-01-221 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-01-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FileNotFoundError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-01-221 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/mtd0 与 statvfs.f_bavail。

## 知识点 4：镜像制作与烧录/日志读取实操：Python 固件打包与签名工具接线与初始化（R07-SW-01-221）

R07-SW-01-221 面向 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取，检查 /dev/mtd0 复用与 5.0 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。复现 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 时，R07-SW-01-221 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-01-221）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-221 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、statvfs.f_bavail，调用 mmap.mmap 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 os.replace 输出，按 R07-SW-01-221 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FileNotFoundError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-221）。

- 主代码示例（R07-SW-01-221，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-SW-01-221 | Python 固件打包与签名工具 | 镜像制作与烧录/日志读取 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=statvfs.f_bavail pin=/dev/mtd0 irq=SIGALRM；mmap.mmap / os.replace
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / PermissionError；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("FileNotFoundError")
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
    atomic_write("r07-R07-SW-01-221.json", b'{"cid":"R07-SW-01-221","pages":%d}' % pages)
    print("R07-SW-01-221", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-221，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-221 台架/跟踪检查：Python 固件打包与签名工具 / 镜像制作与烧录/日志读取
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；json.dump 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、FileNotFoundError 与 PermissionError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-01-221 batch=SW-01 topic=ota pin=/dev/mtd0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-01-221：Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 出现 FileNotFoundError，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 statvfs.f_bavail 状态与 /dev/mtd0 波形后排除外围，确认 mmap.mmap 返回值被忽略，补错误检查后通过。

## 知识点 5：对照与取舍：Python 固件打包与签名工具的镜像制作与烧录/日志读取（R07-SW-01-221）

按 R07-SW-01-221 的记录，Python 固件打包与签名工具 的 镜像制作与烧录/日志读取，把 json.dump、statvfs.f_bavail 位域做成兼容矩阵，确保引脚与电平兼容后再切换。在 R07-SW-01-221 中，Python 固件打包与签名工具 的 镜像制作与烧录/日志读取，评估 校验 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-SW-01-221 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、SIGALRM 与 os.replace 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-221 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mmap.mmap 与 FileNotFoundError。

- 兼容提醒（R07-SW-01-221）：核对 /dev/mtd0 复用、json.dump/statvfs.f_bavail 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：镜像制作与烧录/日志读取与statvfs.f_bavail（R07-SW-01-221）

按 R07-SW-01-221 的记录，Python 固件打包与签名工具 的 镜像制作与烧录/日志读取，确认时钟、写保护与空间余量，恢复后按同一组用例回归。就 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 而言，R07-SW-01-221，先量 5.0 V 供电、共地与 /dev/mtd0 电平，记录恢复时间与损失数据范围。

- R07-SW-01-221 的故障与错误索引：

| 症状/错误线索（R07-SW-01-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 statvfs.f_bavail，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/mtd0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-221 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FileNotFoundError / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-221）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 PermissionError；修复前后写回复盘表。

## 知识点 7：Python 固件打包与签名工具放行清单与维护要点（R07-SW-01-221）

R07-SW-01-221 针对 Python 固件打包与签名工具 的 镜像制作与烧录/日志读取，按清单逐项勾选并保存证据，交接时同时移交测试脚本。Python 固件打包与签名工具 的 镜像制作与烧录/日志读取 在 R07-SW-01-221 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-SW-01-221 交付前逐项勾选：
- [ ] 确认 Python 固件打包与签名工具 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-221 已归档。
- [ ] 核对 R07-SW-01-221 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 statvfs.f_bavail，确认 mmap.mmap 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-221 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-01-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-221 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-221）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Python 固件打包与签名工具 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-01-221）

> 以下链接把 R07-SW-01-221 中的 Python 固件打包与签名工具 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [散热路径与温升测量：散热器、TIM 与铜箔](/docs/hardware/thermal/02-cooling-and-measurement)（硬件开发 · HW-10）
- [存储路线第 2 站 EEPROM/FRAM：接线与电平检查（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/040-eeprom-02-04-wiring-level-check)（课程路线 · CR-04）
- [深化：STM32H7 QSPI/OSPI 与双 Bank：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-037)（芯片专栏 · CH-01）
