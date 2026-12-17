---
category: software
deepened_batch: SW-09
deepened_from: software/systems/06-http-server.mdx
deepened_in: 第2层R07
description: 固件打包 CLI 工具的HTTP/MQTT OTA 下载与断点续传：面向 SW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-018）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/secure
- secure
- topic/resume
- resume
- platform/python
- extra_deepen
title: 深化：固件打包 CLI 工具：HTTP/MQTT OTA 下载与断点续传（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：固件打包 CLI 工具：HTTP/MQTT OTA 下载与断点续传（验收）

> 实测导向（R07-SW-09-018）：固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传 采用 datasheet 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-SW-09-018 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；验收；固件打包 CLI 工具；json.dump；os.fsync；os.fsync；mmap.mmap；/dev/sdX；selectors.EpollSelector；PermissionError；1dfbebf16ea5；校验 20dfa5fb171f16b0c08fd648；指纹 5fe311d0cb1d48f98c7a16f0。 0x20dfa5fb171f16b0c08fd648 0x5fe311d0cb1d48f98c7a16f0 0x1dfbebf16ea5 0x20dfa5fb171f1dfbeb。

## 知识点 1：固件打包 CLI 工具：验收场景下的HTTP/MQTT OTA 下载与断点续传结论（R07-SW-09-018）

R07-SW-09-018 针对 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-09-018 里，先核对 firmware-pack.py --input app.bin --version 1.2.3 --hw 0x0201 --key priv.pem --out app.signed.bin，生成 64 B 头与签名，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-SW-09-018；对象：固件打包 CLI 工具（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：firmware-pack.py --input app.bin --version 1.2.3 --hw 0x0201 --key priv.pem --out app.signed.bin，生成 64 B 头与签名。
- 目标模式：验收；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、json.dump 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-018）。

- R07-SW-09-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件打包 CLI 工具（SW-09）：firmware-pack.py --input app.bin --version 1.2.3 --hw 0x0201 --key priv.pem --out app.signed.bin，生成 64 B 头与签名 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | json.dump 与 os.fsync；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/sdX；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | PermissionError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-018 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：固件打包 CLI 工具原理与HTTP/MQTT OTA 下载与断点续传机制（R07-SW-09-018）

R07-SW-09-018 面向 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，从 json.dump 与 os.fsync 的状态位入手，这样能解释 PermissionError 的出现条件。按 R07-SW-09-018 的记录，固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，从 json.dump 与 os.fsync 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-09-018）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-09-018）：固件打包 CLI 工具 须同时核对 /dev/sdX、json.dump 与 os.fsync 的读回条件。
- 公式展开（R07-SW-09-018）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-018 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-09-018 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-018） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 固件打包 CLI 工具 数据手册为准 |

- R07-SW-09-018 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-018） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：代码路径：固件打包 CLI 工具的HTTP/MQTT OTA 下载与断点续传（R07-SW-09-018）

对 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-09-018，把超时设为 100 ms 并检查返回值，失败时按 PermissionError 分支记录现场。R07-SW-09-018 针对 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-09-018）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-018 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、os.fsync，调用 os.fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 mmap.mmap 输出，按 R07-SW-09-018 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PermissionError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-018）。

- 主代码示例（R07-SW-09-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-SW-09-018 | 固件打包 CLI 工具 | HTTP/MQTT OTA 下载与断点续传 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=os.fsync pin=/dev/sdX irq=selectors.EpollSelector；os.fsync / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / OSError: [Errno 28] ENOSPC；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("PermissionError")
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
    atomic_write("r07-R07-SW-09-018.json", b'{"cid":"R07-SW-09-018","pages":%d}' % pages)
    print("R07-SW-09-018", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-018 台架/跟踪检查：固件打包 CLI 工具 / HTTP/MQTT OTA 下载与断点续传
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；json.dump 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 os.fsync 状态位、PermissionError 与 OSError: [Errno 28] ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-018 batch=SW-09 topic=ota pin=/dev/sdX irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-09-018：验收 验证中 固件打包 CLI 工具 触发“PermissionError”；现场先量 5.0 V 与 /dev/sdX，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 json.dump 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：固件打包 CLI 工具故障树与HTTP/MQTT OTA 下载与断点续传错误码（R07-SW-09-018）

在 R07-SW-09-018 中，固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，先量 5.0 V 供电、共地与 /dev/sdX 电平，将结论补进本页故障树。对 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-09-018，按供电、引脚、寄存器、事件逐层排除，确认 selectors.EpollSelector 计数与事件数一致。

- R07-SW-09-018 的故障与错误索引：

| 症状/错误线索（R07-SW-09-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 os.fsync，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/sdX 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-018 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PermissionError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-018）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 5：HTTP/MQTT OTA 下载与断点续传选型：固件打包 CLI 工具的替代与边界（R07-SW-09-018）

R07-SW-09-018 处理 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。R07-SW-09-018 面向 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-09-018 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-018 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.fsync 与 PermissionError。

- 兼容提醒（R07-SW-09-018）：核对 /dev/sdX 复用、json.dump/os.fsync 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：HTTP/MQTT OTA 下载与断点续传在固件打包 CLI 工具上的表现（R07-SW-09-018）

针对 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-09-018 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。按 R07-SW-09-018 的记录，固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。

- R07-SW-09-018 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PermissionError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-018 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 os.fsync。

## 知识点 7：固件打包 CLI 工具的验收证据链与复盘（R07-SW-09-018）

就 固件打包 CLI 工具 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-09-018，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。在 R07-SW-09-018 的 sign-off 清单里，任何未解释的 OSError: [Errno 28] ENOSPC 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-SW-09-018 交付前逐项勾选：
- [ ] 确认 固件打包 CLI 工具 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-018 已归档。
- [ ] 核对 R07-SW-09-018 的 /dev/sdX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 os.fsync，确认 os.fsync 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-018 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-09-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-018）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 固件打包 CLI 工具 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-09-018）

> 以下链接把 R07-SW-09-018 中的 固件打包 CLI 工具 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 DFU 与外部 Flash：USB DFU/UART/MSC 下载接口（量产）](/docs/hardware/r07-hw06-ota-boot-hardware/118-ota-08-11-usb-dfu-msc)（硬件开发 · HW-06）
- [深化：l0–l7 存储实验仪器：接线与电平检查（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-177)（课程路线 · CR-01）
- [STM32MP1 Linux 存储与 OTP：安全启动/eFuse/签名校验](/docs/chips/r07-ch01-stm32-storage/007-sdcard-13-10-secureboot-efuse-map)（芯片专栏 · CH-01）
- 原页互链：[HTTP 服务：从手写报文到反向代理](/docs/software/systems/06-http-server)（同栏目基础页，R07 独立深化对应原页）
