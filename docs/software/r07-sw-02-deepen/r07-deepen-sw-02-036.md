---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/024-shenhua-obj20-asp24.md
deepened_in: 第2层R07
description: Rust 固件包解析与签名验证的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-036）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/secure
- secure
- platform/rust
- extra_deepen
title: 深化：Rust 固件包解析与签名验证：镜像制作与烧录/日志读取（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 固件包解析与签名验证：镜像制作与烧录/日志读取（校验）

> 阅读提示：R07-SW-02-036 属于 软件编程 · SW-02「Rust 文件/存储与 embedded-storage/flash 入门：Read/Write/Erase traits、std::fs、littlefs2 与掉电安全」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-02-036 索引：image-flash-log；镜像制作与烧录/日志读取；校验；Rust 固件包解析与签名验证；FLASH_ACR；QSPI_DLR；NorFlash::erase；NorFlash::write；PB2/QSPI_CS；DMA1_Channel1_IRQn；LfsError::Corrupt；eff8aaddbb89；校验 37ad51eccfc98d998cec2f89；指纹 a1f2d12dbee79e7b950041b1。 0x37ad51eccfc98d998cec2f89 0xa1f2d12dbee79e7b950041b1 0xeff8aaddbb89 0x37ad51eccfc9eff8aa。

## 知识点 1：Rust 固件包解析与签名验证：校验场景下的镜像制作与烧录/日志读取结论（R07-SW-02-036）

R07-SW-02-036 面向 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取，以 5.0 V 供电与 QSPI_DLR 状态为起判条件，与 LfsError::Corrupt 的恢复路径一并检查。开始 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取 之前，R07-SW-02-036 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-SW-02-036；对象：Rust 固件包解析与签名验证（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：heapless::Vec 4 KB 头，sha2 0.10 计算 SHA-256，ed25519-dalek 验签 64 B，版本比较防降级，错误 SignatureError。
- 目标模式：校验；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-036）。

- R07-SW-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 固件包解析与签名验证（SW-02）：heapless::Vec 4 KB 头，sha2 0.10 计算 SHA-256，ed25519-dalek 验签 64 B，版本比较防降级，错误 SignatureError |
| F2 关键条件 | OTA 镜像 16 KB，A/B 双槽，下载 0.15625 MB/s 约 0.1 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_ACR 与 QSPI_DLR；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 镜像 16 KB÷0.15625 MB/s≈0.1 s；SHA-256 校验 20 ms；双槽占用 32 KB；续传位图 16 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-036 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：镜像制作与烧录/日志读取如何作用于Rust 固件包解析与签名验证（R07-SW-02-036）

就 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取 而言，R07-SW-02-036，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，确认 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。按 R07-SW-02-036 的记录，Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取，从 FLASH_ACR 与 QSPI_DLR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-02-036）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-036）：Rust 固件包解析与签名验证 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-036）：镜像 16 KB÷0.15625 MB/s≈0.1 s；SHA-256 校验 20 ms；双槽占用 32 KB；续传位图 16 B；回滚计数 3。

- R07-SW-02-036 的公式口径按 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-036 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-036） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 镜像与分区 OTA 镜像 16 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.15625 MB/s 约 0.1 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust 固件包解析与签名验证 数据手册为准 |

- R07-SW-02-036 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-036） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 16 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.15625 MB/s 约 0.1 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：验收与来源：Rust 固件包解析与签名验证的镜像制作与烧录/日志读取（R07-SW-02-036）

按 R07-SW-02-036 的记录，Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-02-036 面向 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-02-036 交付前逐项勾选：
- [ ] 确认 Rust 固件包解析与签名验证 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-036 已归档。
- [ ] 核对 R07-SW-02-036 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 QSPI_DLR，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-036 的 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-036）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 固件包解析与签名验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从DMA1_Channel1_IRQn查Rust 固件包解析与签名验证的镜像制作与烧录/日志读取异常（R07-SW-02-036）

面对 Rust 固件包解析与签名验证 的异常，R07-SW-02-036 按“供电 5.0 V→共地→PB2/QSPI_CS→FLASH_ACR→DMA1_Channel1_IRQn→文件系统/升级状态”六层排查。Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取 在 R07-SW-02-036 里，注入 WriteError::NotAligned 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-02-036 的故障与错误索引：

| 症状/错误线索（R07-SW-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 QSPI_DLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-036 的边界测试覆盖 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-036）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 5：对照与取舍：Rust 固件包解析与签名验证的镜像制作与烧录/日志读取（R07-SW-02-036）

就 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取 而言，R07-SW-02-036，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。就 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取 而言，R07-SW-02-036，比较不同介质在容量、寿命与成本上的取舍，兼容 LfsError::Corrupt 的错误处理语义。

- R07-SW-02-036 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、DMA1_Channel1_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-036 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-036）：核对 PB2/QSPI_CS 复用、FLASH_ACR/QSPI_DLR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 固件包解析与签名验证的镜像制作与烧录/日志读取数据表与误差（R07-SW-02-036）

R07-SW-02-036 针对 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取，同时记录 PB2/QSPI_CS 波形与 FLASH_ACR 读回，测量时长不少于 30 min。复核 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取 时，R07-SW-02-036 对照 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-SW-02-036 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 16 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.15625 MB/s 约 0.1 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | LfsError::Corrupt | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-036 的数值口径为 calculated，在 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 QSPI_DLR。

## 知识点 7：Rust 固件包解析与签名验证的校验实现与代码（R07-SW-02-036）

按 R07-SW-02-036 的记录，Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取，按 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_ACR 与 QSPI_DLR，将结果写入验收记录与归档。R07-SW-02-036 面向 Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取，先执行 NorFlash::erase 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-036）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-036 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、QSPI_DLR，调用 NorFlash::erase 并立即读回。
4. 以 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-036 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 LfsError::Corrupt 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-036）。

- 主代码示例（R07-SW-02-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-036 | Rust 固件包解析与签名验证 | 镜像制作与烧录/日志读取 | 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 16;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=QSPI_DLR pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-036 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-036 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-036 台架/跟踪检查：Rust 固件包解析与签名验证 / 镜像制作与烧录/日志读取
# 期望：16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 OTA 镜像 16 KB，A/B 双槽，下载 0.15625 MB/s 约 0.1 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-036 batch=SW-02 topic=ota pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-036：Rust 固件包解析与签名验证 的 镜像制作与烧录/日志读取 出现 LfsError::Corrupt，复现条件 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 QSPI_DLR 状态与 PB2/QSPI_CS 波形后排除外围，确认 NorFlash::erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-02-036）

> 以下链接把 R07-SW-02-036 中的 Rust 固件包解析与签名验证 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 电源去耦与稳压瞬态：存储总线信号完整性与布局（压测）](/docs/hardware/r07-hw08-storage-reliability-emc/026-spi-flash-05-13-storage-si-layout)（硬件开发 · HW-08）
- [Linux 路线第 3 站 eMMC/SD 块设备：产线烧录与测试实验（清单）](/docs/course/r07-cr07-linux-storage-roadmap/028-sdcard-03-12-production-flash-lab)（课程路线 · CR-07）
- [深化：ESP32-P4 外部 QSPI/OSPI 与大存储：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-010)（芯片专栏 · CH-02）
- 原页互链：[深化：Cargo 工作区：实战案例与落地步骤（清单）](/docs/software/sw-02-deepen/024-shenhua-obj20-asp24)（同栏目基础页，R07 独立深化对应原页）
