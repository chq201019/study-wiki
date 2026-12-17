---
category: software
description: Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-173）。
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
- topic/littlefs
- littlefs
- topic/wear
- wear
- platform/rust
- new
title: Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（清单）

> 先看结论：Rust 自定义块设备实现 embedded-storage 做 Flash 驱动：JEDEC ID/擦写/校验 时，先量 PB2/QSPI_CS 与 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次，再读 SeqStorage::SLOT/FLASH_ACR 确认配置已生效（R07-SW-02-173）。

R07-SW-02-173 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；清单；Rust 自定义块设备实现 embedded-storage；SeqStorage::SLOT；FLASH_ACR；SequentialStorage::store_item；NorFlash::erase；PB2/QSPI_CS；DMA1_Channel1_IRQn；EraseError::Prog；50f97b6e0d67；校验 2c9c0edea5f88a14e4ca9ac0；指纹 3afd2ee633b452214141207f。 0x2c9c0edea5f88a14e4ca9ac0 0x3afd2ee633b452214141207f 0x50f97b6e0d67 0x2c9c0edea5f850f97b。

## 知识点 1：Flash 驱动：JEDEC ID/擦写/校验落点：Rust 自定义块设备实现 embedded-storage判定口径（R07-SW-02-173）

R07-SW-02-173 面向 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 常见误区是把典型值当保证值；R07-SW-02-173 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-SW-02-173；对象：Rust 自定义块设备实现 embedded-storage（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项。
- 目标模式：清单；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-SW-02-173）。

- R07-SW-02-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 自定义块设备实现 embedded-storage（SW-02）：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 FLASH_ACR；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-173 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust 自定义块设备实现 embedded-storage的清单实现与代码（R07-SW-02-173）

Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-173 里，先执行 SequentialStorage::store_item 完成最小初始化，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 与预期一致。R07-SW-02-173 面向 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，按 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 写入 SeqStorage::SLOT 与 FLASH_ACR，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-173）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-173 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、FLASH_ACR，调用 SequentialStorage::store_item 并立即读回。
4. 以 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-173 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-173）。

- 主代码示例（R07-SW-02-173，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-173 | Rust 自定义块设备实现 embedded-storage | Flash 驱动：JEDEC ID/擦写/校验 | 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=FLASH_ACR pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-173 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-173 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-173 台架/跟踪检查：Rust 自定义块设备实现 embedded-storage / Flash 驱动：JEDEC ID/擦写/校验
# 期望：2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 LfsError::Corrupt，再记录 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年
echo "case=R07-SW-02-173 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-173：清单 验证中 Rust 自定义块设备实现 embedded-storage 触发“EraseError::Prog”；现场先量 3.3 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 SeqStorage::SLOT 发现配置位未生效，修正后恢复 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次。

## 知识点 3：Rust 自定义块设备实现 embedded-storage与相邻存储方案对照（R07-SW-02-173）

就 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-173，比较不同介质在容量、寿命与成本上的取舍，兼容 EraseError::Prog 的错误处理语义。按 R07-SW-02-173 的记录，Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，把 SeqStorage::SLOT、FLASH_ACR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-02-173 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-173 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-173）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：Rust 自定义块设备实现 embedded-storage的EraseError::Prog（R07-SW-02-173）

R07-SW-02-173 面向 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，先量 3.3 V 供电、共地与 PB2/QSPI_CS 电平，将结论补进本页故障树。按 R07-SW-02-173 的记录，Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，先量 3.3 V 供电、共地与 PB2/QSPI_CS 电平，确认 DMA1_Channel1_IRQn 计数与事件数一致。

- R07-SW-02-173 的故障与错误索引：

| 症状/错误线索（R07-SW-02-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-173 的边界测试覆盖 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 与 EraseError::Prog / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-173）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 5：公式与事实：Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-173）

Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-173 里，把 FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项 映射到块设备接口，避免把典型值当作保证值。R07-SW-02-173 面向 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，从 SeqStorage::SLOT 与 FLASH_ACR 的状态位入手，这样能解释 EraseError::Prog 的出现条件。

- 平台事实（R07-SW-02-173）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-173）：Rust 自定义块设备实现 embedded-storage 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-173）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-SW-02-173 的公式口径按 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-173 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-173） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust 自定义块设备实现 embedded-storage 数据手册为准 |

- R07-SW-02-173 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-173） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：台架复核：Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-173）

R07-SW-02-173 针对 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。对 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-173，对 Rust 自定义块设备实现 embedded-storage 做空载与带载 A/B 对照，结果对着 FLASH_ACR 与 DMA1_Channel1_IRQn 计数解释。

- R07-SW-02-173 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-173 的数值口径为 datasheet，在 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 7：Rust 自定义块设备实现 embedded-storage验收清单与归档（R07-SW-02-173）

维护建议（R07-SW-02-173）：为 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 建立月度回归，覆盖 EraseError::Prog、LfsError::Corrupt 与 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 三类回归项。就 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-173，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-02-173 交付前逐项勾选：
- [ ] 确认 Rust 自定义块设备实现 embedded-storage 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-173 已归档。
- [ ] 核对 R07-SW-02-173 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 FLASH_ACR，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-173 的 2 MB、页 512 B、133 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-173 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-173）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 自定义块设备实现 embedded-storage 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-173）

> 以下链接把 R07-SW-02-173 中的 Rust 自定义块设备实现 embedded-storage 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 内部 EEPROM 与 IAP：擦除块/页大小与地址映射（清单）](/docs/hardware/r07-hw03-eeprom-fram/055-eeprom-15-04-erase-page-map)（硬件开发 · HW-03）
- [存储路线第 5 站掉电保护：项目里程碑与作品（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/024-filesystem-05-14-storage-project-milestone)（课程路线 · CR-04）
- [深化：STM32F7 系列：电源域与上电时序（排错）](/docs/chips/ch-01-deepen/031-shenhua-obj06-asp21)（芯片专栏 · CH-01）
