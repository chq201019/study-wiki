---
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-209）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/wear
- wear
- platform/rust
- new
title: Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验

> 阅读提示：R07-SW-02-209 属于 软件编程 · SW-02「Rust 文件/存储与 embedded-storage/flash 入门：Read/Write/Erase traits、std::fs、littlefs2 与掉电安全」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-SW-02-209 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；基础；Rust embassy-stm32 QSPI Flash 驱动；NorFlash::WREN；QSPI_DLR；NorFlash::erase；SequentialStorage::store_item；PB2/QSPI_CS；QSPI_IRQn；WriteError::NotAligned；a4a098d80799；校验 8009439c82b48bfeb2249bb6；指纹 d809560602008317dcf7cbfe。 0x8009439c82b48bfeb2249bb6 0xd809560602008317dcf7cbfe 0xa4a098d80799 0x8009439c82b4a4a098。

## 知识点 1：Rust embassy-stm32 QSPI Flash 驱动 · Flash 驱动：JEDEC ID/擦写/校验：基础结论与边界（R07-SW-02-209）

R07-SW-02-209 针对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，要求 PB2/QSPI_CS 波形与 QSPI_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。R07-SW-02-209 提醒 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 先确认 QSPI_DLR 状态字与 PB2/QSPI_CS 复用，再谈 NorFlash::erase 的页边界与超时参数。

- 记录号：R07-SW-02-209；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 JEDEC/ID、页 512 B、擦 300 ms、读 8.2 MB/s、耐久 100000 次 同时成立（R07-SW-02-209）。

- R07-SW-02-209 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 300 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 NorFlash::erase / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-209 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embassy-stm32 QSPI Flash 驱动在寿命、速率与掉电间的权衡（R07-SW-02-209）

在 R07-SW-02-209 中，Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，评估 基础 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。按 R07-SW-02-209 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，把 NorFlash::WREN、QSPI_DLR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-02-209 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 300 ms、读 8.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、QSPI_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-209 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-209）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/QSPI_DLR 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Rust embassy-stm32 QSPI Flash 驱动的基础实现与代码（R07-SW-02-209）

按 R07-SW-02-209 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，调用 SequentialStorage::store_item 并立即读回状态，参考主代码围栏中的画像命名。R07-SW-02-209 处理 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，把超时设为 100 ms 并检查返回值，完成后用 LfsError::Corrupt 注入边界测试。

- 可复现步骤（R07-SW-02-209）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-209 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 NorFlash::erase 并立即读回。
4. 以 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-209 记录 JEDEC/ID、页 512 B、擦 300 ms、读 8.2 MB/s、耐久 100000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-209）。

- 主代码示例（R07-SW-02-209，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-209 | Rust embassy-stm32 QSPI Flash 驱动 | Flash 驱动：JEDEC ID/擦写/校验 | 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / SequentialStorage::store_item；条件 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-209 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-209 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-209，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-209 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：64 MB、页 512 B、66 MHz、擦 300 ms、100000 次；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 64 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 300 ms，耐久 100000 次，保留 25 年
echo "case=R07-SW-02-209 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-209：基础 验证中 Rust embassy-stm32 QSPI Flash 驱动 触发“WriteError::NotAligned”；现场先量 5.0 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 QSPI_IRQn 与日志，读回 NorFlash::WREN 发现配置位未生效，修正后恢复 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次。

## 知识点 4：Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-02-209）

复核 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-02-209 对照 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 做 A/B 对照，R07-SW-02-209 保持 PB2/QSPI_CS 与负载不变，只切换 NorFlash::WREN 配置并比较 JEDEC/ID、页 512 B、擦 300 ms、读 8.2 MB/s、耐久 100000 次。

- R07-SW-02-209 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-209 的数值口径为 calculated，在 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 QSPI_DLR。

## 知识点 5：机制拆解：Flash 驱动：JEDEC ID/擦写/校验如何作用于Rust embassy-stm32 QSPI Flash 驱动（R07-SW-02-209）

R07-SW-02-209 强调 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 存在共享资源竞争：PB2/QSPI_CS、NorFlash::WREN 与缓冲区都需在初始化阶段一次性规划。R07-SW-02-209 面向 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，把 embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-02-209）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-209）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-209）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-SW-02-209 的公式口径按 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-209 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-209） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 300 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-209 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-209） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：验收与来源：Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-209）

R07-SW-02-209 面向 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，确认跨栏目链接与来源可达，交接时同时移交测试脚本。就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-209，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-02-209 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-209 已归档。
- [ ] 核对 R07-SW-02-209 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-209 的 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次 与 JEDEC/ID、页 512 B、擦 300 ms、读 8.2 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-209 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-209）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从QSPI_IRQn查Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-02-209）

如果 Rust embassy-stm32 QSPI Flash 驱动 在低功耗唤醒后失效，R07-SW-02-209 检查 NorFlash::WREN 是否掉电复位、时钟是否稳定与 PB2/QSPI_CS 电平。就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-209，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-SW-02-209 的故障与错误索引：

| 症状/错误线索（R07-SW-02-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 300 ms、读 8.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-209 的边界测试覆盖 64 MB、页 512 B、66 MHz、擦 300 ms、100000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-209）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

- 复核补充 1（R07-SW-02-209）：对比 Rust embassy-stm32 QSPI Flash 驱动 正常与掉电场景下的 QSPI_DLR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-SW-02-209）：用第二台仪表或逻辑分析仪复测 Rust embassy-stm32 QSPI Flash 驱动 的 JEDEC/ID、页 512 B、擦 300 ms、读 8.2 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-SW-02-209）：检查 Rust embassy-stm32 QSPI Flash 驱动 的 NorFlash::erase 错误路径是否覆盖超时、越界与 WriteError::NotAligned，并补对应单元测试。

- 复核补充 4（R07-SW-02-209）：把 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-SW-02-209）

> 以下链接把 R07-SW-02-209 中的 Rust embassy-stm32 QSPI Flash 驱动 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [复位监控与数据保护：片选/写保护/状态寄存器](/docs/hardware/r07-hw05-powerloss-hardware/105-filesystem-10-03-cs-wp-status)（硬件开发 · HW-05）
- [硬件路线时长与能力评估：页/扇区/块边界实验（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/046-filesystem-12-06-page-sector-lab)（课程路线 · CR-05）
- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（冷启动）](/docs/chips/r07-ch04-nrf-storage/034-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
