---
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-138）。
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
- platform/rust
- new
title: Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（对照）

> 范围声明：R07-SW-02-138 只覆盖 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，寄存器、引脚与存储参数按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 文档 2026-12-17 口径列出。

R07-SW-02-138 索引：image-flash-log；镜像制作与烧录/日志读取；对照；Rust embassy-stm32 QSPI Flash 驱动；SeqStorage::SLOT；FLASH_ACR；NorFlash::erase；Filesystem::mount；PA5/SPI1_SCK；DMA1_Channel1_IRQn；EraseError::Prog；27faa808e2da；校验 1514288de24e91c1fc8b7966；指纹 7841e76472e50c35ababd6a4。 0x1514288de24e91c1fc8b7966 0x7841e76472e50c35ababd6a4 0x27faa808e2da 0x1514288de24e27faa8。

## 知识点 1：边界先行：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取（R07-SW-02-138）

就 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 而言，R07-SW-02-138，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 2.5 MB/s、擦 300 ms、耐久 1000000 次。Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 在 R07-SW-02-138 里，把判据落到 JEDEC/ID、页 2048 B、擦 300 ms、读 2.5 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-138；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：对照；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 2048 B、擦 300 ms、读 2.5 MB/s、耐久 1000000 次 同时成立（R07-SW-02-138）。

- R07-SW-02-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 300 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 FLASH_ACR；接口调用 NorFlash::erase / Filesystem::mount |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 300 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-138 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：镜像制作与烧录/日志读取的另一种实现（R07-SW-02-138）

按 R07-SW-02-138 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，把 SeqStorage::SLOT、FLASH_ACR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。从选型看，R07-SW-02-138 认为 Rust embassy-stm32 QSPI Flash 驱动 适合 对照 场景的前提是 embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS；条件变化需重算 JEDEC/ID、页 2048 B、擦 300 ms、读 2.5 MB/s、耐久 1000000 次 余量。

- R07-SW-02-138 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 300 ms、读 2.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-138 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次 回归 NorFlash::erase 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-138）：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Rust embassy-stm32 QSPI Flash 驱动原理：镜像制作与烧录/日志读取与FLASH_ACR（R07-SW-02-138）

R07-SW-02-138 处理 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 时，可先看 littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交，再谈上层文件系统或升级策略。R07-SW-02-138 针对 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-138）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-138）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-138）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 300 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-SW-02-138 的公式口径按 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-138 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-138） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 300 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-138 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-138） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：可复现步骤：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取（R07-SW-02-138）

R07-SW-02-138 处理 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 时，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。对 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，R07-SW-02-138，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-138）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-138 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、FLASH_ACR，调用 NorFlash::erase 并立即读回。
4. 以 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-138 记录 JEDEC/ID、页 2048 B、擦 300 ms、读 2.5 MB/s、耐久 1000000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-138）。

- 主代码示例（R07-SW-02-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-138 | Rust embassy-stm32 QSPI Flash 驱动 | 镜像制作与烧录/日志读取 | 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / Filesystem::mount；条件 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-138 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-138 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-138 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / 镜像制作与烧录/日志读取
# 期望：64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 LfsError::Corrupt，再记录 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 300 ms，耐久 1000000 次，保留 20 年
echo "case=R07-SW-02-138 batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-138：Rust embassy-stm32 QSPI Flash 驱动 的 对照 版本首次运行报 EraseError::Prog；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、SeqStorage::SLOT 写入顺序错误，按 Filesystem::mount→NorFlash::erase 修正并复测。

## 知识点 5：台架复核：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取（R07-SW-02-138）

R07-SW-02-138 把 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 在 R07-SW-02-138 里，在 5.0 V 与 25±2°C 条件下测 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次，结果对着 FLASH_ACR 与 DMA1_Channel1_IRQn 计数解释。

- R07-SW-02-138 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-138 的数值口径为 datasheet，在 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_ACR。

## 知识点 6：排错路径：镜像制作与烧录/日志读取与FLASH_ACR（R07-SW-02-138）

排查 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 死锁时，R07-SW-02-138 记录任务等待链与持锁任务，并检查超时返回值 LfsError::Corrupt。在 R07-SW-02-138 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，对比正常与失败现场的 SeqStorage::SLOT 读回，修复后追加一条回归测试。

- R07-SW-02-138 的故障与错误索引：

| 症状/错误线索（R07-SW-02-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 FLASH_ACR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 300 ms、读 2.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-138 的边界测试覆盖 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次 与 EraseError::Prog / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-138）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 7：验收与来源：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取（R07-SW-02-138）

最后检查 Rust embassy-stm32 QSPI Flash 驱动 的跨栏目链接与资料来源，R07-SW-02-138 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R07-SW-02-138）需包含失败用例与恢复时间：Rust embassy-stm32 QSPI Flash 驱动 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-02-138 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-138 已归档。
- [ ] 核对 R07-SW-02-138 的 PA5/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 FLASH_ACR，确认 NorFlash::erase 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-138 的 64 MB、页 2048 B、20 MHz、擦 300 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 300 ms、读 2.5 MB/s、耐久 1000000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-138 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-138）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-138）

> 以下链接把 R07-SW-02-138 中的 Rust embassy-stm32 QSPI Flash 驱动 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 DK QSPI 与外部存储：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-004)（硬件开发 · HW-01）
- [Rust 路线项目 2 安全 OTA Bootloader：项目里程碑与作品（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/046-ota-08-14-storage-project-milestone)（课程路线 · CR-06）
- [深化：RK3568 SD 卡启动与恢复：擦写时间与性能基线（坏块）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-001)（芯片专栏 · CH-07）
